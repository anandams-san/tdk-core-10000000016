#!/bin/sh
#########################################################################
# If not stated otherwise in this file or this component's Licenses.txt
# file the following copyright and licenses apply:
#
# Copyright 2026 RDK Management
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#########################################################################

fail()
{
    echo "DETAIL:$1"
    echo "OUTPUT:FAILURE"
    exit 1
}

valid_interface()
{
    case "$1" in
        ""|*[!A-Za-z0-9_.:-]*) return 1 ;;
        *) return 0 ;;
    esac
}

valid_temp_path()
{
    case "$1" in
        /tmp/dhcpv6_*) temp_name=${1#/tmp/dhcpv6_} ;;
        *) return 1 ;;
    esac
    case "$temp_name" in
        */*) return 1 ;;
        *[!A-Za-z0-9_.-]*|*..*|"") return 1 ;;
        *) return 0 ;;
    esac
}

valid_service()
{
    case "$1" in
        dibbler-server|radvd) return 0 ;;
        *) return 1 ;;
    esac
}

valid_config_path()
{
    case "$1" in
        /*) ;;
        *) return 1 ;;
    esac
    case "$1" in
        *[!A-Za-z0-9_./-]*|*..*) return 1 ;;
        *) return 0 ;;
    esac
}

service_status()
{
    service_name=$1
    valid_service "$service_name" || fail "Unsupported service"
    service_state=$(sudo systemctl show -p ActiveState --value "$service_name") \
        || fail "Unable to read service state"
    echo "DETAIL:$service_name=$service_state"
    echo "OUTPUT:SUCCESS"
}

service_stop()
{
    service_name=$1
    valid_service "$service_name" || fail "Unsupported service"
    sudo systemctl stop "$service_name" || fail "Unable to stop service"
    service_state=$(sudo systemctl show -p ActiveState --value "$service_name") \
        || fail "Unable to verify service state"
    [ "$service_state" = "inactive" ] || fail "Service did not stop"
    echo "DETAIL:$service_name=$service_state"
    echo "OUTPUT:SUCCESS"
}

service_start()
{
    service_name=$1
    valid_service "$service_name" || fail "Unsupported service"
    sudo systemctl start "$service_name" || fail "Unable to start service"
    service_state=$(sudo systemctl show -p ActiveState --value "$service_name") \
        || fail "Unable to verify service state"
    [ "$service_state" = "active" ] || fail "Service did not start"
    echo "DETAIL:$service_name=$service_state"
    echo "OUTPUT:SUCCESS"
}

radvd_profile()
{
    config_file=$1
    interface=$2
    valid_config_path "$config_file" || fail "Invalid radvd configuration path"
    valid_interface "$interface" || fail "Invalid radvd interface"
    sudo test -r "$config_file" || fail "radvd configuration is not readable"
    service_state=$(sudo systemctl show -p ActiveState --value radvd) \
        || fail "Unable to read radvd state"
    [ "$service_state" = "active" ] || fail "radvd is not active"
    profile=$(sudo awk -v target="$interface" '
        /^[[:space:]]*#/ { next }
        !found && $1 == "interface" && $2 == target { found = 1 }
        found {
            sub(/#.*/, "")
            print
            opens = gsub(/\{/, "{")
            closes = gsub(/\}/, "}")
            depth += opens - closes
            if (opens > 0) started = 1
            if (started && depth == 0) exit
        }
        END {
            if (!found || !started || depth != 0) exit 1
        }
    ' "$config_file") || fail "Configured radvd interface block was not found"
    echo "DETAIL:radvd=$service_state"
    printf '%s\n' "$profile"
    echo "OUTPUT:SUCCESS"
}

# Match the pool directive within its Dibbler class or pd-class block.
pool_in_block()
{
    sudo awk -v kind="$2" -v want="$3" -v directive="$4" '
        { sub(/[#;].*/, ""); gsub(/^[ \t]+|[ \t]+$/, "") }
        !inblk && $1 == kind && $0 ~ /\{/ { inblk = 1; depth = 0 }
        inblk {
            if ($1 == directive && $2 == want) ok = 1
            depth += gsub(/\{/, "{") - gsub(/\}/, "}")
            if (depth <= 0) inblk = 0
        }
        END { exit ok ? 0 : 1 }
    ' "$1"
}

service_config()
{
    config_file=$1
    expected_iana=$2
    expected_pd=$3
    sudo test -r "$config_file" || fail "Dibbler configuration is not readable"
    sudo pgrep -x dibbler-server >/dev/null 2>&1 || fail "dibbler-server is not active"
    pool_in_block "$config_file" class "$expected_iana" pool || fail "Configured IA_NA pool does not match"
    pool_in_block "$config_file" pd-class "$expected_pd" pd-pool || fail "Configured IA_PD pool does not match"
    echo "DETAIL:dibbler-server active; configured IA_NA and IA_PD pools found"
    echo "OUTPUT:SUCCESS"
}

capture_start()
{
    interface=$1
    pcap=$2
    pid_file=$3
    filter=$4
    valid_interface "$interface" || fail "Invalid Simulator capture interface"
    valid_temp_path "$pcap" && valid_temp_path "$pid_file" || fail "Capture paths must be under /tmp/dhcpv6_*"
    [ -n "$filter" ] || fail "Capture filter is required"
    # nohup keeps tcpdump alive after the SSH session closes
    printf 'COMMAND [SIMULATOR]: sudo nohup tcpdump -U -ni %s -s 0 -w %s "%s" (background; output -> %s.log)\n' \
        "$interface" "$pcap" "$filter" "$pcap"
    sudo nohup tcpdump -U -ni "$interface" -s 0 -w "$pcap" "$filter" </dev/null >"${pcap}.log" 2>&1 &
    capture_pid=$!
    echo "$capture_pid" > "$pid_file" || fail "Unable to save tcpdump PID"
    sleep 1
    echo "COMMAND [SIMULATOR]: sudo kill -0 $capture_pid"
    sudo kill -0 "$capture_pid" >/dev/null 2>&1 \
        || fail "tcpdump failed to start: $(head -n 3 "${pcap}.log" 2>/dev/null | tr '\n' ' ')"
    echo "DETAIL:tcpdump PID $capture_pid"
    echo "OUTPUT:SUCCESS"
}

capture_status()
{
    pid_file=$1
    valid_temp_path "$pid_file" || fail "PID path must be under /tmp/dhcpv6_*"
    [ -r "$pid_file" ] || fail "Capture PID file is missing"
    capture_pid=$(cat "$pid_file")
    case "$capture_pid" in
        ""|*[!0-9]*) fail "Invalid capture PID" ;;
    esac
    echo "COMMAND [SIMULATOR]: sudo kill -0 $capture_pid"
    sudo kill -0 "$capture_pid" >/dev/null 2>&1 || fail "tcpdump is not running"
    echo "DETAIL:tcpdump PID $capture_pid is running"
    echo "OUTPUT:SUCCESS"
}

capture_stop()
{
    pid_file=$1
    valid_temp_path "$pid_file" || fail "PID path must be under /tmp/dhcpv6_*"
    [ -r "$pid_file" ] || fail "Capture PID file is missing"
    capture_pid=$(cat "$pid_file")
    case "$capture_pid" in
        ""|*[!0-9]*) fail "Invalid capture PID" ;;
    esac
    echo "COMMAND [SIMULATOR]: sudo kill -9 $capture_pid"
    # tcpdump runs as root, so signalling/probing it needs sudo
    sudo kill -9 "$capture_pid" >/dev/null 2>&1 || fail "Unable to stop tcpdump"
    wait_count=0
    while sudo kill -0 "$capture_pid" >/dev/null 2>&1 && [ "$wait_count" -lt 10 ]; do
        sleep 1
        wait_count=$((wait_count + 1))
    done
    sudo kill -0 "$capture_pid" >/dev/null 2>&1 && fail "tcpdump did not stop"
    echo "DETAIL:tcpdump stopped"
    echo "OUTPUT:SUCCESS"
}

cleanup_file()
{
    file_path=$1
    valid_temp_path "$file_path" || fail "Cleanup path must be under /tmp/dhcpv6_*"
    echo "COMMAND [SIMULATOR]: sudo rm -f -- $file_path"
    sudo rm -f -- "$file_path" || fail "Unable to remove temporary file"
    echo "OUTPUT:SUCCESS"
}

case "$1" in
    service_config) shift; service_config "$@" ;;
    service_status) shift; service_status "$@" ;;
    service_stop) shift; service_stop "$@" ;;
    service_start) shift; service_start "$@" ;;
    radvd_profile) shift; radvd_profile "$@" ;;
    capture_start) shift; capture_start "$@" ;;
    capture_status) shift; capture_status "$@" ;;
    capture_stop) shift; capture_stop "$@" ;;
    cleanup_file) shift; cleanup_file "$@" ;;
    *) fail "Unsupported Simulator operation" ;;
esac
