#!/bin/bash

##########################################################################
# If not stated otherwise in this file or this component's Licenses.txt
# file the following copyright and licenses apply:
#
# Copyright 2017 RDK Management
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
##########################################################################
#

# Check whether the SSID to be connected is listed in the network
is_ssid_available()
{
        value="$(nmcli device wifi list | grep $var2)"
        echo "OUTPUT:$value"
}

# Connect to the WIFI SSID
wifi_ssid_connect()
{
        value="$(nmcli device wifi connect $var2 password $var3 | tr -cd [:print:])"
	printf "OUTPUT:$value"
}

# Connect to the WIFI SSID,wlan interface and BSSID
wifi_ssid_bssid_connect()
{
        value="$(nmcli device wifi connect $var2 bssid $var3 password $var4 | tr -cd [:print:])"
        printf "OUTPUT:$value"
}

# Connect to the WIFI SSID with security mode None
wifi_ssid_connect_openSecurity()
{
        value="$(nmcli device wifi connect $var2 | tr -cd [:print:])"
        printf "OUTPUT:$value"
}
# Disconnect from the WIFI SSID
wifi_ssid_disconnect()
{
        value="$(nmcli device disconnect $var2 | tr -cd [:print:])"
        echo "OUTPUT:$value"
}

# Get the IP address of the WLAN after connecting to WIFI
get_wlan_ip_address()
{
#       Uncomment the line L1 and comment out L2 if using Ubuntu version = 16.04
#       Uncomment the line L2 and comment out L1 if using Ubuntu version = 18.04
#       L1 below
#       value="$(ifconfig $var2 | grep "$var3" | cut -d ':' -f 2 | cut -d ' ' -f 1)"
#       L2 below
        value="$(ifconfig $var2 | grep -m1 "$var3" | tr -s ' ' | cut -d ' ' -f 3)"
        echo "OUTPUT:$value"
}

# Get the globalIPV6 address of the WLAN after connecting to it
get_wlan_ipv6_address()
{
        value="$(ifconfig -a $var2 | grep "$var3" | tr -s " " | grep -v -i Link | grep 'prefixlen 128' | awk '{print $2}' | head -1)"
        echo "OUTPUT:$value"
}


# Get the subnet mask of the WLAN after connecting to WIFI
get_wlan_subnet_mask()
{
#      Uncomment the line L1 and comment out L2 if using Ubuntu version = 16.04
#      Uncomment the line L2 and comment out L1 if using Ubuntu version = 18.04
#      L1 below
#      value="$(ifconfig $var2 | grep "$var3" | cut -d ':' -f 4 | cut -d ' ' -f 1)"
#      L2 below
       value="$(ifconfig $var2 | grep "$var3" | tr -s ' ' | cut -d ' ' -f 5)"
       echo "OUTPUT:$value"
}

# Get the current SSID name of the WIFI connected
get_connected_ssid_name()
{
        value="$(nmcli device |grep $var2| awk '{ print $4 }' | grep -Ev "^--$|^$")"
        echo "OUTPUT:$value"
}

# Get the current channel number of the WIFI connected
get_channel_number()
{
        value="$(nmcli device wifi list |grep $var2| awk '{ print $5 }')"
        echo "OUTPUT:$value"
}

# Get the current channel number of the WIFI connected with same ssid and different bssid
get_channel_number_bssid()
{
        value="$(nmcli device wifi | awk '/^\*/ {print $5}')"
        echo "OUTPUT:$value"
}

# Get the current bit rate of the WIFI connected
get_bit_rate()
{
        value="$(nmcli device wifi list |grep $var2| awk '{ print $5 }')"
        echo "OUTPUT:$value"
}

# Get the current security mode of the WIFI connected
get_security_mode()
{
        # Uncomment the below line and comment next line if Ubuntu version < 22.04
        # value="$(nmcli device wifi list |grep $var2| awk '{ print $9 }')"
        value="$(nmcli device wifi list |grep $var2| awk '{ print $10 }')"
        echo "OUTPUT:$value"
}

# Refresh the wifi network of the WLAN client
refresh_wifi_network()
{
        wifi_off="$(nmcli radio wifi off > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        wifi_on="$(nmcli radio wifi on > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        if [ $wifi_off = "SUCCESS" ] && [ $wifi_on = "SUCCESS" ]; then
                echo "OUTPUT:SUCCESS"
        else
                echo "OUTPUT:FAILURE"
        fi
}

#Bring up interface
bringup_interface()
{
        up="$(ifconfig $var2 up > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        sleep 5
        if [ $up = "SUCCESS" ]; then
                echo "OUTPUT:SUCCESS"
        else
                echo "OUTPUT:FAILURE"
        fi

}
#Bring down interface
bringdown_interface()
{
        down="$(ifconfig $var2 down > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        sleep 5
        if [ $down = "SUCCESS" ]; then
                echo "OUTPUT:SUCCESS"
        else
                echo "OUTPUT:FAILURE"
        fi
}

#Verify ping to a network
ping_to_network()
{
        route_add_cmd="$(sudo ip route add $var3 via $var4 > /dev/null && echo "SUCCESS" || echo "FAILURE")"
	sleep 10
        ping_cmd="$(ping -I $var2 -c 3 $var3 > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        route_del_cmd="$(sudo ip route delete $var3 via $var4 > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        if [ $route_add_cmd = "SUCCESS" ] && [ $ping_cmd = "SUCCESS" ]  && [ $route_del_cmd = "SUCCESS" ]; then
                echo "OUTPUT:SUCCESS"
        else
                echo "OUTPUT:FAILURE"
        fi
}

#Verify ping to a host url
ping_to_host()
{
        route_add_cmd="$(sudo route add -net $var2 netmask 255.255.255.255 gw $var3 dev $var4  > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        sleep 10
        ping_cmd="$(ping -I $var4 -c 3 $var2 > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        route_del_cmd="$(sudo route del -net $var2 netmask 255.255.255.255 gw $var3 dev $var4  > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        if [ $route_add_cmd = "SUCCESS" ] && [ $ping_cmd = "SUCCESS" ]  && [ $route_del_cmd = "SUCCESS" ]; then
                echo "OUTPUT:SUCCESS"
        else
                echo "OUTPUT:FAILURE"
        fi
}

# IPv6 ping to a host url
ipv6_ping_to_host()
{
        ping_cmd="$(ping -6 -I $var3 -c 3 $var2 > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        if [ $ping_cmd = "SUCCESS" ]; then
                echo "OUTPUT:SUCCESS"
        else
                echo "OUTPUT:FAILURE"
        fi
}

#To send http request to a network
wget_http_network()
{
        value="$(wget --bind-address=$var2 -q --tries=1 -T 60 http://$var3:$var4 && echo "SUCCESS" || echo "FAILURE")"
        echo "OUTPUT:$value"
}

#To send https request to a network
wget_https_network()
{
        value="$(wget --bind-address=$var2 -q --tries=1 -T 60 https://$var3:$var4 --no-check-certificate && echo "SUCCESS" || echo "FAILURE")"
        echo "OUTPUT:$value"
}

# To get the MAC address of the wlan client
get_wlan_mac()
{
#       Uncomment the line L1 and comment out L2 if using Ubuntu version = 16.04
#       Uncomment the line L2 and comment out L1 if using Ubuntu version = 18.04
#       L1 below
#       value="$(ifconfig $var2 | grep HWaddr | awk '{ print $5 }')"
#       L2 below
        value="$(ifconfig $var2 | grep ether | tr -s ' ' | cut -d ' ' -f 3)"
        echo "OUTPUT:$value"
}

# To delete the saved wifi connection in the wlan client
delete_saved_wifi_connections()
{
        ls_2ghz=""
        ls_5ghz=""
        ls_6ghz=""
        ls_wifi=""

        if [ -z "$var3" ] && [ -z "$var4" ]; then
                ls_wifi="$(find /etc/NetworkManager/system-connections/ -type f -name "$var2.nmconnection")"

        elif [ "$var2" = "$var3" ] && [ "$var3" = "$var4" ]; then
                ls_2ghz="$(find /etc/NetworkManager/system-connections/ -type f -name "$var2.nmconnection")"

        elif [ "$var2" = "$var3" ]; then
                ls_2ghz="$(find /etc/NetworkManager/system-connections/ -type f -name "$var2.nmconnection")"
                ls_6ghz="$(find /etc/NetworkManager/system-connections/ -type f -name "$var4.nmconnection")"

        elif [ "$var2" = "$var4" ]; then
                ls_2ghz="$(find /etc/NetworkManager/system-connections/ -type f -name "$var2.nmconnection")"
                ls_5ghz="$(find /etc/NetworkManager/system-connections/ -type f -name "$var3.nmconnection")"

        elif [ "$var3" = "$var4" ]; then
                ls_2ghz="$(find /etc/NetworkManager/system-connections/ -type f -name "$var2.nmconnection")"
                ls_5ghz="$(find /etc/NetworkManager/system-connections/ -type f -name "$var3.nmconnection")"

        else
                ls_2ghz="$(find /etc/NetworkManager/system-connections/ -type f -name "$var2.nmconnection")"
                ls_5ghz="$(find /etc/NetworkManager/system-connections/ -type f -name "$var3.nmconnection")"
                ls_6ghz="$(find /etc/NetworkManager/system-connections/ -type f -name "$var4.nmconnection")"
        fi

        if [ -n "$ls_wifi" ]; then
                wifi="$(rm -f "/etc/NetworkManager/system-connections/${var2}.nmconnection" && echo SUCCESS || echo FAILURE)"
                wifi_connection="$(nmcli connection delete "$var2" >/dev/null 2>&1 && echo SUCCESS || echo FAILURE)"
        else
                wifi="SUCCESS"
                wifi_connection="SUCCESS"
        fi

        if [ -n "$ls_2ghz" ]; then
                wifi_2ghz="$(rm -f "/etc/NetworkManager/system-connections/${var2}.nmconnection" && echo SUCCESS || echo FAILURE)"
                wifi_2ghz_connection="$(nmcli connection delete "$var2" >/dev/null 2>&1 && echo SUCCESS || echo FAILURE)"
        else
                wifi_2ghz="SUCCESS"
                wifi_2ghz_connection="SUCCESS"
        fi

        if [ -n "$ls_5ghz" ]; then
                wifi_5ghz="$(rm -f "/etc/NetworkManager/system-connections/${var3}.nmconnection" && echo SUCCESS || echo FAILURE)"
                wifi_5ghz_connection="$(nmcli connection delete "$var3" >/dev/null 2>&1 && echo SUCCESS || echo FAILURE)"
        else
                wifi_5ghz="SUCCESS"
                wifi_5ghz_connection="SUCCESS"
        fi

        if [ -n "$ls_6ghz" ]; then
                wifi_6ghz="$(rm -f "/etc/NetworkManager/system-connections/${var4}.nmconnection" && echo SUCCESS || echo FAILURE)"
                wifi_6ghz_connection="$(nmcli connection delete "$var4" >/dev/null 2>&1 && echo SUCCESS || echo FAILURE)"
        else
                wifi_6ghz="SUCCESS"
                wifi_6ghz_connection="SUCCESS"
        fi

        if [ -z "$var3" ] && [ -z "$var4" ]; then
                if [ "$wifi" = "SUCCESS" ] &&
                   [ "$wifi_connection" = "SUCCESS" ]; then
                        echo "OUTPUT:SUCCESS"
                else
                        echo "OUTPUT:FAILURE"
                fi
        else
                if [ "$wifi_2ghz" = "SUCCESS" ] &&
                   [ "$wifi_5ghz" = "SUCCESS" ] &&
                   [ "$wifi_6ghz" = "SUCCESS" ] &&
                   [ "$wifi_2ghz_connection" = "SUCCESS" ] &&
                   [ "$wifi_5ghz_connection" = "SUCCESS" ] &&
                   [ "$wifi_6ghz_connection" = "SUCCESS" ]; then
                        echo "OUTPUT:SUCCESS"
                else
                        echo "OUTPUT:FAILURE"
                fi
        fi
}

# Telnet to the client devices
telnetToClient()
{
         value="$({
sleep 2
echo $var3
sleep 2
echo $var4
sleep 1
echo exit
} | telnet $var2 | tr "\n" " ")"
        echo "OUTPUT:$value"
}

# FTP to the client devices
ftpToClient()
{
value="$(SERVER=$var2
USER=$var3
PASSW=$var4

ftp -v -n $SERVER <<END_OF_SESSION
user $USER $PASSW
END_OF_SESSION
)"
echo "OUTPUT:$value"
}

# To get the Access point of the wlan client
get_wlan_accesspoint()
{
        value="$(iwconfig $var2 | grep "Access Point" | awk '{ print $6 }')"
        echo "OUTPUT:$value"
}

add_static_route()
{
        value="$(sudo route add -net $var2 netmask 255.255.255.255 gw $var3 dev $var4  > /dev/null && echo "SUCCESS" || echo "FAILURE")"

        echo "OUTPUT:$value"
}

del_static_route()
{
        value="$(sudo route del -net $var2 netmask 255.255.255.255 gw $var3 dev $var4  > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        echo "OUTPUT:$value"
}

nslookup_in_client()
{
        outStatus="$(nslookup $var2 $var3)"
        outStatus=$(printf "%s " $outStatus)
        site=$(echo $var2 | sed 's/^.\{4\}//g')
        case $outStatus in
            *"Non-authoritative answer: Name: $var2 Address:"*) value="SUCCESS";;
            *"Non-authoritative answer: $var2 canonical name = $site. Name: $site Address:"*) value="SUCCESS";;
            *)value="FAILURE"
        esac
        echo "OUTPUT:$value"
}

#To start iperf server in one of the clients
tcp_init_server_perf()
{
        iperf -s -B $var3 -t $var4 -i $var5 > $var2 &
        value="$(ps aux | grep iperf | grep -v grep > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        echo "OUTPUT:$value"
}

#To start iperf client in machine to be tested
tcp_request_perf()
{
        iperf -f m -c $var2 -B $var3 -t $var5 -i $var6 > $var4 2>&1 &
        bindStatus="$(cat $var4 | grep "bind failed:" && echo "FAILURE" || echo "SUCCESS")"
        echo "bindStatus:$bindStatus"
        if [ $bindStatus = "SUCCESS" ]; then
                value="$(cat $var4 | grep bits/sec | awk '{ print $7 }' | tail -1)"
                echo "OUTPUT:$value"
        else
                echo "OUTPUT:"
        fi
}

#To parse the output from iperf client and find the throughput data of machine under test
tcp_get_client_throughput()
{
        bindStatus="$(cat $var2 | grep "bind failed:" && echo "FAILURE" || echo "SUCCESS")"
        echo "bindStatus:$bindStatus"
        if [ $bindStatus = "SUCCESS" ]; then
                value="$(cat $var2 | grep bits/sec | awk '{ print $7 }' | tr '\n' ',')"
                #remove the trailing ,
                value=${value%?}
                #save the throughput output into a file
                echo $value>$var3
                echo "OUTPUT:$value"
        else
                echo "OUTPUT:"
        fi
}

# To set the TCP server in listening mode
tcp_init_server()
{
        #If server port is provided as input
        if [ -n $var4 ]; then
            rm -rf $var2
            iperf -s -B $var3 -i 1 -p $var4 > $var2 &
        #If server port is not provided take default port
        else
            iperf -s -B $var3 > $var2 &
        fi

        value="$(ps aux | grep iperf | grep -v grep > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        echo "OUTPUT:$value"
}

#To send TCP request from client to server
tcp_request()
{
        iperf -c $var2 -B $var3 > $var4 2>&1
        bindStatus="$(cat $var4 | grep "bind failed:" && echo "FAILURE" || echo "SUCCESS")"
        echo "bindStatus:$bindStatus"
        if [ $bindStatus = "SUCCESS" ]; then
                # Uncomment below line and comment out next line if Ubuntu version < 22.04
                # value="$(cat $var4 | grep bits/sec | cut -d ' ' -f 11)"
                value="$(cat $var4 | grep bits/sec | awk '{ print $7 }' | tail -1)"
                echo "OUTPUT:$value"
        else
                echo "OUTPUT:"
        fi
}

#To get the bandwidth from server
validate_tcp_server_output()
{
        serverOutput="$(awk '/bits\/sec/ {for(i=1;i<=NF;i++) if($i ~ /bits\/sec/) {bw=$(i-1)}} END {print bw}' $var2)"
        echo "OUTPUT:$serverOutput"
        deleteTmpFile="$(sudo rm $var2 > /dev/null && echo "SUCCESS" || echo "FAILURE")"
}

#To get the throughput from server
validate_tcp_server_output_throughput()
{
        serverOutput="$(awk '/bits\/sec/ {for(i=1;i<=NF;i++) if($i ~ /bits\/sec/) {bw=$(i-1)}} END {print bw}' $var2)"
        size="$(awk '/bits\/sec/ {for(i=1;i<=NF;i++) if($i ~ /bits\/sec/) {unit=$i}} END {print unit}' $var2)"
        echo "OUTPUT:$serverOutput $size"
        deleteTmpFile="$(sudo rm $var2 > /dev/null && echo "SUCCESS" || echo "FAILURE")"
}

# To set the UDP server in listening mode
udp_init_server()
{
        #If server port and server log file is provided as input
        if [ -n $var3 -a -n $var4 ]; then
            rm -rf $var2
            iperf -u -s -B $var3 -i 1 -p $var4 > $var2 &
        #If server port and server log file not provided as input
        else
            iperf -s -B $var2 -u &
        fi

        value="$(ps aux | grep iperf | grep -v grep > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        echo "OUTPUT:$value"
}

#To send UDP request from client to server
udp_request()
{
        iperf -c $var2 -B $var4 -u > $var3 2>&1
        bindStatus="$(cat $var3 | grep "bind failed:" && echo "FAILURE" || echo "SUCCESS")"
        if [ $bindStatus = "SUCCESS" ]; then
                echo "OUTPUT:SUCCESS"
        else
                echo "OUTPUT:"
        fi
}

#To validate the UDP output
validate_udp_output()
{
        bandwidth="$(cat $var2 | grep bits/sec | awk '{ print $7 }' | tail -1)"
        # Uncomment below line and comment out next line if Ubuntu version < 22.04
        # lossPercentage="$(cat $var2 | grep bits/sec | awk '{ print $13 }' | tail -1)"
        lossPercentage="$(cat $var2 | grep bits/sec | awk '{ print $12 }' | tail -1)"
        echo "OUTPUT:$bandwidth,$lossPercentage"
        deleteTmpFile="$(sudo rm $var2 > /dev/null && echo "SUCCESS" || echo "FAILURE")"
}

#To kill iperf pid
kill_iperf()
{
        pkill iperf
        value="$(ps aux | grep iperf | grep -v "grep" > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        echo "OUTPUT:$value"
}

#File transfer via FTP from Wlan to LAN using PUT command
ftpFromWlan()
{
FTP_FILE=$var5
touch $FTP_FILE
value="$(SERVER=$var2
USER=$var3
PASSW=$var4
ftp -v -n $SERVER <<END_OF_SESSION
user $USER $PASSW
put $FTP_FILE
END_OF_SESSION
rm -rf $FTP_FILE
)"
echo "OUTPUT:$value"

}

#transfer the test file from LAN to WLAN using GET command
ftpFromlan()
{
FTP_FILE=$var5
rm -rf $FTP_FILE
value="$(SERVER=$var2
USER=$var3
PASSW=$var4
ftp -v -n $SERVER <<END_OF_SESSION
user $USER $PASSW
get $FTP_FILE
END_OF_SESSION
)"
echo "OUTPUT:$value"
}

#Verify the FTP download
validate_FTP()
{
        FTP_FILE=$var2
        value="$(ls -lrt $FTP_FILE > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        echo "OUTPUT:$value"
}

#To do ssh to client machines
ssh_to_client()
{
#      Uncomment the line L1 and comment out L2 if using Ubuntu version = 16.04
#      Uncomment the line L2 and comment out L1 if using Ubuntu version = 18.04
#      L1 below
#      value="$(sshpass -p$var2 ssh -o UserKnownHostsFile=/dev/null -o StrictHostKeychecking=no $var3@$var4 ifconfig $var5 | grep $var6 | cut -d ':' -f 2 | cut -d ' ' -f 1)"
#      L2 below
       value="$(sshpass -p$var2 ssh -o UserKnownHostsFile=/dev/null -o StrictHostKeychecking=no $var3@$var4 ifconfig $var5 | grep -m1 $var6 | tr -s ' ' | cut -d ' ' -f 3)"
       echo "OUTPUT:$value"
}

#To start node
start_node()
{
        export DISPLAY=:0
#       Uncomment the lines L1 and comment out L2 if using Selenium version = 3.141.59
#       Uncomment the lines L2 and comment out L1 if using Selenium version = 4.9.0
#       L1 below
#       java -jar $var2 -role node -host $var5 -hub http://$var3:4444/grid/register/ > $var4 2>&1 &
#       L2 below
        java -jar $var2 node --hub http://$var3:4444/grid/register/ > $var4 2>&1 &
        sleep 20
#       L1 below
#       value="$(cat $var4 | grep "The node is registered to the hub and ready to use" > /dev/null && echo "SUCCESS" || echo "FAILURE")"
#       L2 below
        value="$(cat $var4 | grep "Node has been added" > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        echo "OUTPUT:$value"
}
#To kill the selenium hub and node
kill_selenium()
{
        value="$(sudo pkill -f "node" > /dev/null 2>&1 && echo "SUCCESS" || echo "FAILURE")"
        echo "OUTPUT:$value"
}

#Triggering port
trigger_port()
{
        protocol=$var4
        if [ "$protocol" = "TCP" ]; then
            nc -v $var2 $var3
        else
            nc -v -u $var2 $var3
        fi
        echo "OUTPUT:SUCCESS"
}

#To start the netcat server
netcat_init_server()
{
        PORT=$var2
        PROTOCOL=$var3
        SERVERFILE=$var4

        if [ $PROTOCOL = "TCP" ]; then
                cat $SERVERFILE | netcat -lvp $PORT > /dev/null &
        else
                cat $SERVERFILE | netcat -u -lvp $PORT > /dev/null &
        fi

        echo "OUTPUT:SUCCESS"
}

#Write content to file
write_msgtofile()
{
        MESSAGE=$var2
        FILE=$var3
        value="$(echo $MESSAGE > $FILE < /dev/null && echo "SUCCESS" || echo "FAILURE")"
        echo "OUTPUT:$value"
}

#To kill netcat pid
kill_netcat()
{
        pkill netcat
        value="$(ps aux | grep netcat | grep -v "grep" > /dev/null && echo "SUCCESS" || echo "FAILURE")"
        echo "OUTPUT:$value"
}

#Read contents of a file
read_fileContent()
{
    FILE=$var2

    if [ -s $FILE ]; then
        value="$(cat $FILE)"
        echo "OUTPUT:$value"
    else
        echo "OUTPUT:FAILURE"
    fi
}

export PATH="$PATH:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"

dhcpv6_fail()
{
        echo "OUTPUT:FAILURE:$1"
        exit 1
}

dhcpv6_valid_temp_path()
{
        case "$1" in
                /tmp/dhcpv6_*) temp_name=${1#/tmp/dhcpv6_} ;;
                *) return 1 ;;
        esac
        case "$temp_name" in
                */*|*..*|*[!A-Za-z0-9_.-]*|"") return 1 ;;
                *) return 0 ;;
        esac
}

dhcpv6_valid_interface()
{
        case "$1" in
                ""|-*|*[!A-Za-z0-9_.:-]*) return 1 ;;
                *) return 0 ;;
        esac
}

dhcpv6_capture_read_pid()
{
        pid_file=$1
        dhcpv6_valid_temp_path "$pid_file" || dhcpv6_fail "Invalid capture PID path"
        [ -r "$pid_file" ] || dhcpv6_fail "Capture PID file is missing"
        capture_pid=$(sudo cat "$pid_file") || dhcpv6_fail "Unable to read capture PID"
        case "$capture_pid" in
                ""|*[!0-9]*) dhcpv6_fail "Invalid capture PID" ;;
        esac
}

dhcpv6_capture_matches()
{
        pcap=$1
        dhcpv6_valid_temp_path "$pcap" || return 1
        capture_command=$(sudo cat "/proc/$capture_pid/cmdline" 2>/dev/null | tr '\000' ' ')
        case "$capture_command" in
                *tcpdump*"$pcap"*) return 0 ;;
                *) return 1 ;;
        esac
}

dhcpv6_capture_start()
{
        interface=$1
        pcap=$2
        pid_file=$3
        log_file=$4
        capture_filter=$5
        dhcpv6_valid_interface "$interface" || dhcpv6_fail "Invalid capture interface"
        dhcpv6_valid_temp_path "$pcap" && dhcpv6_valid_temp_path "$pid_file" \
                && dhcpv6_valid_temp_path "$log_file" || dhcpv6_fail "Capture paths must be under /tmp/dhcpv6_*"
        [ -n "$capture_filter" ] || dhcpv6_fail "Capture filter is required"
        sudo sh -c 'nohup tcpdump -U -ni "$1" -s 0 -w "$2" "$3" </dev/null >"$5" 2>&1 & echo $! >"$4"' \
                dhcpv6-capture "$interface" "$pcap" "$capture_filter" "$pid_file" "$log_file" \
                || dhcpv6_fail "Unable to start tcpdump"
        sleep 1
        dhcpv6_capture_read_pid "$pid_file"
        sudo kill -0 "$capture_pid" >/dev/null 2>&1 \
                && dhcpv6_capture_matches "$pcap" \
                || dhcpv6_fail "tcpdump failed to start: $(sudo cat "$log_file" 2>/dev/null | tr '\n' ' ')"
        echo "OUTPUT:tcpdump started on $interface with PID $capture_pid (filter: $capture_filter)"
}

dhcpv6_capture_status()
{
        pid_file=$1
        pcap=$2
        dhcpv6_capture_read_pid "$pid_file"
        sudo kill -0 "$capture_pid" >/dev/null 2>&1 \
                && dhcpv6_capture_matches "$pcap" || dhcpv6_fail "tcpdump is not running for the requested PCAP"
        echo "OUTPUT:tcpdump PID $capture_pid is running"
}

dhcpv6_capture_stop()
{
        pid_file=$1
        pcap=$2
        dhcpv6_valid_temp_path "$pcap" || dhcpv6_fail "Invalid capture PCAP path"
        dhcpv6_capture_read_pid "$pid_file"
        stop_signal="none"
        if sudo kill -0 "$capture_pid" >/dev/null 2>&1; then
                dhcpv6_capture_matches "$pcap" || dhcpv6_fail "Capture PID does not match the requested tcpdump"
                if ! sudo kill -INT "$capture_pid" 2>/dev/null; then
                        sudo kill -0 "$capture_pid" >/dev/null 2>&1 \
                                && dhcpv6_fail "Unable to interrupt tcpdump"
                fi
                stop_signal="SIGINT"
                attempts=0
                while [ "$attempts" -lt 5 ] \
                        && sudo kill -0 "$capture_pid" >/dev/null 2>&1; do
                        sleep 1
                        attempts=$((attempts + 1))
                done
                if sudo kill -0 "$capture_pid" >/dev/null 2>&1; then
                        sudo kill -9 "$capture_pid" || dhcpv6_fail "Unable to force-stop tcpdump"
                        stop_signal="SIGKILL"
                        sleep 1
                fi
        fi
        sudo kill -0 "$capture_pid" >/dev/null 2>&1 && dhcpv6_fail "tcpdump did not stop"
        capture_bytes=$(sudo wc -c "$pcap" 2>/dev/null | awk 'NR == 1 {print $1}')
        case "$capture_bytes" in
                ""|*[!0-9]*) dhcpv6_fail "Unable to read stopped PCAP size" ;;
        esac
        capture_log=$(sudo tail -n 10 "${pcap}.log" 2>/dev/null | tr '\n' ' ')
        [ -n "$capture_log" ] || capture_log="(empty or unavailable)"
        echo "OUTPUT:tcpdump stopped (PID $capture_pid; signal=$stop_signal; pcap_bytes=$capture_bytes); tcpdump_log=$capture_log"
}

dhcpv6_capture_cleanup()
{
        pcap=$1
        pid_file=$2
        log_file=$3
        dhcpv6_valid_temp_path "$pcap" && dhcpv6_valid_temp_path "$pid_file" \
                && dhcpv6_valid_temp_path "$log_file" || dhcpv6_fail "Cleanup paths must be under /tmp/dhcpv6_*"
        sudo rm -f -- "$pcap" "$pid_file" "$log_file" || dhcpv6_fail "Unable to remove capture files"
        echo "OUTPUT:Removed $pcap $pid_file $log_file"
}

dhcpv6_valid_sysctl_key()
{
        case "$1" in
                accept_dad|accept_ra|autoconf|disable_ipv6|use_tempaddr|temp_prefered_lft|temp_valid_lft) return 0 ;;
                *) return 1 ;;
        esac
}

dhcpv6_valid_number()
{
        case "$1" in
                ""|*[!0-9]*) return 1 ;;
                *) return 0 ;;
        esac
}

dhcpv6_valid_sysctl_value()
{
        if [ "$1" = "use_tempaddr" ] && [ "$2" = "-1" ]; then
                return 0
        fi
        dhcpv6_valid_number "$2"
}

dhcpv6_valid_ping_source()
{
        case "$1" in
                *:*)
                        case "$1" in ""|*[!0-9A-Fa-f:]*) return 1 ;; esac
                        ;;
                *)
                        dhcpv6_valid_interface "$1" || return 1
                        ;;
        esac
}

dhcpv6_sysctl_get()
{
        interface=$1
        key=$2
        dhcpv6_valid_interface "$interface" || dhcpv6_fail "Invalid interface"
        dhcpv6_valid_sysctl_key "$key" || dhcpv6_fail "Unsupported sysctl key"
        value=$(sysctl -n "net.ipv6.conf.$interface.$key" 2>&1) || dhcpv6_fail "$value"
        echo "OUTPUT:$value"
}

dhcpv6_sysctl_set()
{
        interface=$1
        dhcpv6_valid_interface "$interface" || dhcpv6_fail "Invalid interface"
        shift
        settings=""
        while [ $# -ge 2 ] && [ -n "$1" ]; do
                dhcpv6_valid_sysctl_key "$1" && dhcpv6_valid_sysctl_value "$1" "$2" || dhcpv6_fail "Invalid sysctl setting"
                settings="$settings net.ipv6.conf.$interface.$1=$2"
                shift 2
        done
        [ -n "$settings" ] || dhcpv6_fail "No sysctl settings supplied"
        output=$(sudo sysctl -w $settings 2>&1) || dhcpv6_fail "$output"
        echo "OUTPUT:$output"
}

dhcpv6_ipv6_settings()
{
        interface=$1
        dhcpv6_valid_interface "$interface" || dhcpv6_fail "Invalid interface"
        accept_dad=$(sysctl -n "net.ipv6.conf.$interface.accept_dad" 2>&1) \
                && accept_ra=$(sysctl -n "net.ipv6.conf.$interface.accept_ra" 2>&1) \
                && autoconf=$(sysctl -n "net.ipv6.conf.$interface.autoconf" 2>&1) \
                || dhcpv6_fail "Unable to read IPv6 settings on $interface"
        echo "OUTPUT:$accept_dad,$accept_ra,$autoconf"
}

dhcpv6_global_addresses()
{
        interface=$1
        dhcpv6_valid_interface "$interface" || dhcpv6_fail "Invalid interface"
        if [ "$2" = "oneline" ]; then
                output=$(ip -6 -o addr show dev "$interface" scope global 2>&1) || dhcpv6_fail "$output"
        else
                output=$(ip -6 addr show dev "$interface" scope global 2>&1) || dhcpv6_fail "$output"
        fi
        echo "OUTPUT:$output"
}

dhcpv6_default_route()
{
        interface=$1
        dhcpv6_valid_interface "$interface" || dhcpv6_fail "Invalid interface"
        output=$(ip -6 route show default dev "$interface" 2>&1) || dhcpv6_fail "$output"
        echo "OUTPUT:$output"
}

dhcpv6_route_get()
{
        target=$1
        source_address=$2
        interface=$3
        case "$target" in
                ""|-*|*[!A-Za-z0-9:._-]*) dhcpv6_fail "Invalid route target" ;;
        esac
        case "$source_address" in
                *:*) case "$source_address" in ""|*[!0-9A-Fa-f:]*) dhcpv6_fail "Invalid source address" ;; esac ;;
                *) dhcpv6_fail "Invalid source address" ;;
        esac
        dhcpv6_valid_interface "$interface" || dhcpv6_fail "Invalid route interface"
        output=$(ip -6 route get "$target" from "$source_address" dev "$interface" 2>&1) \
                || dhcpv6_fail "$output"
        echo "OUTPUT:$output"
}

dhcpv6_flush_global_addresses()
{
        interface=$1
        dhcpv6_valid_interface "$interface" || dhcpv6_fail "Invalid interface"
        output=$(sudo ip -6 addr flush dev "$interface" scope global 2>&1) || dhcpv6_fail "$output"
        echo "OUTPUT:SUCCESS"
}

dhcpv6_router_solicit()
{
        interface=$1
        dhcpv6_valid_interface "$interface" || dhcpv6_fail "Invalid interface"
        output=$(rdisc6 -1 "$interface" 2>&1)
        status=$?
        [ "$status" -eq 2 ] && dhcpv6_fail "TIMEOUT: Router Solicitation timed out: $output"
        [ "$status" -eq 0 ] || dhcpv6_fail "rdisc6 failed (rc=$status): $output"
        echo "OUTPUT:$output"
}

dhcpv6_wait_global_address()
{
        interface=$1
        seconds=$2
        dhcpv6_valid_interface "$interface" || dhcpv6_fail "Invalid interface"
        dhcpv6_valid_number "$seconds" || dhcpv6_fail "Invalid wait time"
        attempt=0
        while [ "$attempt" -lt "$seconds" ]; do
                if ip -6 -o addr show dev "$interface" scope global \
                        | awk '$0 ~ /inet6 / && $0 !~ / (tentative|dadfailed)( |$)/ {found=1} END {exit !found}'; then
                        echo "OUTPUT:SUCCESS"
                        return 0
                fi
                sleep 1
                attempt=$((attempt + 1))
        done
        dhcpv6_fail "No global IPv6 address on $interface after $seconds seconds"
}

dhcpv6_ping_loss()
{
        target=$1
        count=${2:-3}
        ping_source=$3
        case "$target" in
                ""|-*|*[!A-Za-z0-9:._-]*) dhcpv6_fail "Invalid ping target" ;;
        esac
        case "$count" in
                ""|*[!0-9]*) dhcpv6_fail "Invalid ping count" ;;
        esac
        [ "$count" -ge 1 ] && [ "$count" -le 20 ] || dhcpv6_fail "Invalid ping count"
        if [ -n "$ping_source" ]; then
                dhcpv6_valid_ping_source "$ping_source" || dhcpv6_fail "Invalid ping source"
                output=$(ping6 -c "$count" -W 5 -I "$ping_source" "$target" 2>&1)
        else
                output=$(ping6 -c "$count" -W 5 "$target" 2>&1)
        fi
        stats=$(echo "$output" | grep 'packet loss')
        [ -n "$stats" ] || dhcpv6_fail "No ping statistics for $target: $output"
        echo "OUTPUT:$stats"
}

dhcpv6_tool_available()
{
        case "$1" in
                ""|*[!A-Za-z0-9_.-]*) dhcpv6_fail "Invalid tool name" ;;
        esac
        output=$(command -v "$1") || dhcpv6_fail "$1 is not installed"
        echo "OUTPUT:$output"
}

dhcpv6_wifi_link_status()
{
        interface=$1
        dhcpv6_valid_interface "$interface" || dhcpv6_fail "Invalid interface"
        output=$(iw dev "$interface" link 2>&1) || dhcpv6_fail "$output"
        echo "OUTPUT:$output"
}

dhcpv6_wifi_profile_uuid()
{
        interface=$1
        dhcpv6_valid_interface "$interface" || dhcpv6_fail "Invalid interface"
        output=$(nmcli -g GENERAL.CON-UUID device show "$interface" 2>&1) || dhcpv6_fail "$output"
        echo "OUTPUT:$output"
}

dhcpv6_wifi_profile_ipv6_method()
{
        profile_uuid=$1
        case "$profile_uuid" in
                ""|*[!A-Fa-f0-9-]*) dhcpv6_fail "Invalid profile UUID" ;;
        esac
        output=$(nmcli -g ipv6.method connection show uuid "$profile_uuid" 2>&1) || dhcpv6_fail "$output"
        echo "OUTPUT:$output"
}

valid_ipv6_route_inputs()
{
        case "$var2" in
                ""|*[!0-9A-Fa-f:.]*) return 1 ;;
        esac
        case "$var3" in
                fe80:*) ;;
                *) return 1 ;;
        esac
        case "$var4" in
                ""|-*|*[!A-Za-z0-9_.:-]*) return 1 ;;
        esac
        return 0
}

add_ipv6_host_route()
{
        valid_ipv6_route_inputs || {
                echo "OUTPUT:FAILURE"
                return 1
        }
        existing_route="$(sudo ip -6 route show "$var2/128" dev "$var4" 2>/dev/null)" || {
                echo "OUTPUT:FAILURE"
                return 1
        }
        [ -z "$existing_route" ] || {
                echo "OUTPUT:EXISTING"
                return 0
        }
        value="$(sudo ip -6 route add "$var2/128" via "$var3" dev "$var4" > /dev/null 2>&1 && echo "SUCCESS" || echo "FAILURE")"
        echo "OUTPUT:$value"
}

del_ipv6_host_route()
{
        valid_ipv6_route_inputs || {
                echo "OUTPUT:FAILURE"
                return 1
        }
        value="$(sudo ip -6 route del "$var2/128" via "$var3" dev "$var4" > /dev/null 2>&1 && echo "SUCCESS" || echo "FAILURE")"
        echo "OUTPUT:$value"
}

# Get the active NetworkManager connection profile for a WLAN interface.
nmcli_get_connection_profile()
{
        if [ -z "$var2" ]; then
                printf 'OUTPUT:1\nWLAN interface is required'
                return
        fi

        result="$(nmcli -g GENERAL.CONNECTION device show "$var2" 2>&1)"
        status=$?
        printf 'OUTPUT:%s\n%s' "$status" "$result"
}

# Get an active WLAN profile and one profile setting.
nmcli_get_connection_profile_setting()
{
        if [ -z "$var2" ] || [ "$var3" != "ipv4.never-default" ]; then
                printf 'OUTPUT:1\nWLAN interface and supported profile setting are required'
                return
        fi

        profile="$(nmcli -g GENERAL.CONNECTION device show "$var2" 2>&1)"
        status=$?
        if [ "$status" -ne 0 ] || [ -z "$profile" ] || [ "$profile" = "--" ]; then
                printf 'OUTPUT:%s\n%s' "$status" "$profile"
                return
        fi

        setting="$(nmcli -g "$var3" connection show id "$profile" 2>&1)"
        status=$?
        printf 'OUTPUT:%s\n%s\n%s' "$status" "$profile" "$setting"
}

# Read supported IPv4 profile settings.
nmcli_get_connection_settings()
{
        case "$var3" in
                "ipv4.never-default"|"ipv4.method,ipv4.addresses,ipv4.gateway,ipv4.never-default")
                        ;;
                *)
                        printf 'OUTPUT:1\nUnsupported NetworkManager profile settings'
                        return
                        ;;
        esac
        if [ -z "$var2" ]; then
                printf 'OUTPUT:1\nWLAN interface is required'
                return
        fi

        profile="$(nmcli -g GENERAL.CONNECTION device show "$var2" 2>&1)"
        status=$?
        if [ "$status" -ne 0 ] || [ -z "$profile" ] || [ "$profile" = "--" ]; then
                if [ "$status" -eq 0 ]; then
                        status=1
                fi
                printf 'OUTPUT:%s\n%s' "$status" "$profile"
                return
        fi

        result="$(nmcli -g "$var3" connection show id "$profile" 2>&1)"
        status=$?
        printf 'OUTPUT:%s\n%s' "$status" "$result"
}

# Read DHCP options from a WLAN interface.
nmcli_get_dhcp_options()
{
        if [ -z "$var2" ]; then
                printf 'OUTPUT:1\nWLAN interface is required'
                return
        fi

        result="$(nmcli -g DHCP4.OPTION device show "$var2" 2>&1)"
        status=$?
        printf 'OUTPUT:%s\n%s' "$status" "$result"
}

# Configure a WLAN connection profile with a manual IPv4 address atomically.
nmcli_set_manual_ipv4()
{
        case "$var4" in
                ""|*[!0-9]*)
                        printf 'OUTPUT:1\nInvalid IPv4 prefix length'
                        return
                        ;;
        esac
        if [ -z "$var2" ] || [ -z "$var3" ] || [ -z "$var5" ] || [ "$var4" -lt 1 ] || [ "$var4" -gt 32 ]; then
                printf 'OUTPUT:1\nWLAN interface, IPv4 address, prefix length and gateway are required'
                return
        fi
        if [ -n "$var6" ] && [ "$var6" != "yes" ] && [ "$var6" != "no" ]; then
                printf 'OUTPUT:1\nipv4.never-default must be yes or no'
                return
        fi

        profile="$(nmcli -g GENERAL.CONNECTION device show "$var2" 2>&1)"
        status=$?
        if [ "$status" -ne 0 ] || [ -z "$profile" ] || [ "$profile" = "--" ]; then
                if [ "$status" -eq 0 ]; then
                        status=1
                fi
                printf 'OUTPUT:%s\n%s' "$status" "$profile"
                return
        fi
        if [ -n "$var6" ]; then
                result="$(nmcli connection modify id "$profile" ipv4.method manual \
                        ipv4.addresses "$var3/$var4" ipv4.gateway "$var5" \
                        ipv4.never-default "$var6" 2>&1)"
        else
                result="$(nmcli connection modify id "$profile" ipv4.method manual \
                        ipv4.addresses "$var3/$var4" ipv4.gateway "$var5" 2>&1)"
        fi
        status=$?
        printf 'OUTPUT:%s\n%s' "$status" "$result"
}

# Activate a NetworkManager connection profile on its WLAN interface.
nmcli_activate_connection()
{
        if [ -z "$var2" ]; then
                printf 'OUTPUT:1\nWLAN interface is required'
                return
        fi

        profile="$(nmcli -g GENERAL.CONNECTION device show "$var2" 2>&1)"
        status=$?
        if [ "$status" -ne 0 ] || [ -z "$profile" ] || [ "$profile" = "--" ]; then
                if [ "$status" -eq 0 ]; then
                        status=1
                fi
                printf 'OUTPUT:%s\n%s' "$status" "$profile"
                return
        fi

        result="$(nmcli connection up id "$profile" ifname "$var2" 2>&1)"
        status=$?
        printf 'OUTPUT:%s\n%s' "$status" "$result"
}

# Restore a WLAN profile to DHCP and optionally restore never-default.
nmcli_restore_dhcp()
{
        if [ -z "$var2" ]; then
                printf 'OUTPUT:1\nWLAN interface is required'
                return
        fi
        if [ -n "$var3" ] && [ "$var3" != "yes" ] && [ "$var3" != "no" ]; then
                printf 'OUTPUT:1\nipv4.never-default must be yes or no'
                return
        fi

        profile="$(nmcli -g GENERAL.CONNECTION device show "$var2" 2>&1)"
        status=$?
        if [ "$status" -ne 0 ] || [ -z "$profile" ] || [ "$profile" = "--" ]; then
                if [ "$status" -eq 0 ]; then
                        status=1
                fi
                printf 'OUTPUT:%s\n%s' "$status" "$profile"
                return
        fi

        if [ -n "$var3" ]; then
                result="$(nmcli connection modify id "$profile" ipv4.method auto \
                        ipv4.addresses '' ipv4.gateway '' ipv4.never-default "$var3" 2>&1)"
        else
                result="$(nmcli connection modify id "$profile" ipv4.method auto \
                        ipv4.addresses '' ipv4.gateway '' 2>&1)"
        fi
        status=$?
        if [ "$status" -eq 0 ]; then
                result="$(nmcli connection up id "$profile" ifname "$var2" 2>&1)"
                status=$?
        fi
        printf 'OUTPUT:%s\n%s' "$status" "$result"
}

# Ping using a configured source IPv4 address.
ping_from_source_ip()
{
        if [ -z "$var2" ] || [ -z "$var3" ]; then
                printf 'OUTPUT:1\nSource and destination IPv4 addresses are required'
                return
        fi

        result="$(ping -I "$var2" -c 3 -W 2 "$var3" 2>&1)"
        status=$?
        printf 'OUTPUT:%s\n%s' "$status" "$result"
}


# Store the arguments to a variable
event=$1
var2=$2
var3=$3
var4=$4
var5=$5
var6=$6

#echo "\r\n";

# Invoke the function based on the argument passed
case $event in
   "wifi_ssid_connect")
        wifi_ssid_connect;;
   "wifi_ssid_bssid_connect")
        wifi_ssid_bssid_connect;;
   "wifi_ssid_connect_openSecurity")
        wifi_ssid_connect_openSecurity;;
   "wifi_ssid_disconnect")
        wifi_ssid_disconnect;;
   "get_wlan_ip_address")
        get_wlan_ip_address;;
   "get_wlan_ipv6_address")
        get_wlan_ipv6_address;;
   "get_wlan_subnet_mask")
        get_wlan_subnet_mask;;
   "get_connected_ssid_name")
        get_connected_ssid_name;;
   "is_ssid_available")
        is_ssid_available;;
   "get_channel_number")
        get_channel_number;;
   "get_channel_number_bssid")
        get_channel_number_bssid;;
   "get_bit_rate")
        get_bit_rate;;
   "get_security_mode")
        get_security_mode;;
   "refresh_wifi_network")
        refresh_wifi_network;;
   "bringdown_interface")
        bringdown_interface;;
   "bringup_interface")
        bringup_interface;;
   "ping_to_network")
        ping_to_network;;
   "ping_to_host")
        ping_to_host;;
   "ipv6_ping_to_host")
        ipv6_ping_to_host;;
   "wget_http_network")
        wget_http_network;;
   "wget_https_network")
        wget_https_network;;
   "get_wlan_mac")
        get_wlan_mac;;
   "delete_saved_wifi_connections")
        delete_saved_wifi_connections;;
   "telnetToClient")
        telnetToClient;;
   "ftpToClient")
        ftpToClient;;
   "get_wlan_accesspoint")
        get_wlan_accesspoint;;
   "add_static_route")
        add_static_route;;
   "del_static_route")
        del_static_route;;
   "nslookup_in_client")
        nslookup_in_client;;
   "tcp_init_server_perf")
        tcp_init_server_perf;;
   "tcp_request_perf")
        tcp_request_perf;;
   "tcp_get_client_throughput")
        tcp_get_client_throughput;;
   "tcp_init_server")
        tcp_init_server;;
   "tcp_request")
        tcp_request;;
   "validate_tcp_server_output")
        validate_tcp_server_output;;
   "validate_tcp_server_output_throughput")
        validate_tcp_server_output_throughput;;
   "udp_init_server")
        udp_init_server;;
   "udp_request")
        udp_request;;
   "validate_udp_output")
        validate_udp_output;;
   "kill_iperf")
        kill_iperf;;
   "ftpFromWlan")
        ftpFromWlan;;
   "ftpFromlan")
        ftpFromlan;;
   "validate_FTP")
        validate_FTP;;
    "ssh_to_client")
        ssh_to_client;;
    "start_node")
        start_node;;
    "kill_selenium")
        kill_selenium;;
    "trigger_port")
        trigger_port;;
    "netcat_init_server")
        netcat_init_server;;
    "write_msgtofile")
        write_msgtofile;;
    "kill_netcat")
        kill_netcat;;
    "read_fileContent")
        read_fileContent;;
   "capture_start")
        dhcpv6_capture_start "$var2" "$var3" "$var4" "$var5" "$var6";;
   "capture_status")
        dhcpv6_capture_status "$var2" "$var3";;
   "capture_stop")
        dhcpv6_capture_stop "$var2" "$var3";;
   "capture_cleanup")
        dhcpv6_capture_cleanup "$var2" "$var3" "$var4";;
   "ipv6_sysctl_get")
        dhcpv6_sysctl_get "$var2" "$var3";;
   "ipv6_sysctl_set")
        dhcpv6_sysctl_set "$var2" "$var3" "$var4" "$var5" "$var6";;
   "ipv6_settings")
        dhcpv6_ipv6_settings "$var2";;
   "ipv6_global_addresses")
        dhcpv6_global_addresses "$var2" "$var3";;
   "ipv6_default_route")
        dhcpv6_default_route "$var2";;
   "ipv6_route_get")
        dhcpv6_route_get "$var2" "$var3" "$var4";;
   "ipv6_flush_global_addresses")
        dhcpv6_flush_global_addresses "$var2";;
   "ipv6_router_solicit")
        dhcpv6_router_solicit "$var2";;
   "ipv6_wait_global_address")
        dhcpv6_wait_global_address "$var2" "$var3";;
   "ipv6_ping_loss")
        dhcpv6_ping_loss "$var2" "$var3" "$var4";;
   "tool_available")
        dhcpv6_tool_available "$var2";;
   "wifi_link_status")
        dhcpv6_wifi_link_status "$var2";;
   "wifi_profile_uuid")
        dhcpv6_wifi_profile_uuid "$var2";;
   "wifi_profile_ipv6_method")
        dhcpv6_wifi_profile_ipv6_method "$var2";;
    "add_ipv6_host_route")
        add_ipv6_host_route;;
    "del_ipv6_host_route")
        del_ipv6_host_route;;
   "nmcli_get_connection_profile")
        nmcli_get_connection_profile;;
   "nmcli_get_connection_profile_setting")
        nmcli_get_connection_profile_setting;;
   "nmcli_get_connection_settings")
        nmcli_get_connection_settings;;
   "nmcli_get_dhcp_options")
        nmcli_get_dhcp_options;;
   "nmcli_set_manual_ipv4")
        nmcli_set_manual_ipv4;;
   "nmcli_activate_connection")
        nmcli_activate_connection;;
   "nmcli_restore_dhcp")
        nmcli_restore_dhcp;;
   "ping_from_source_ip")
        ping_from_source_ip;;
   *) echo "Invalid Argument passed";;
esac
