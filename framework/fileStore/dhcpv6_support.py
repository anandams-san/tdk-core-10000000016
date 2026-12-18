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
##########################################################################

from decimal import Decimal, InvalidOperation
import ipaddress
import json
import posixpath
import re
import shlex
import uuid
import pexpect
from pexpect import pxssh
import tdkbE2EUtility
from tdkutility import (
    doSysutilExecuteCommand,
    getTR181Value,
    setTR181Value,
)


def script_output_text(output):
    # Function Name: Script Output Text
    # Syntax      : script_output_text(output)
    # Description : Strip OUTPUT:/DETAIL: protocol markers from testbed script output for display.
    # Parameters  : output
    # Return Value: (text, marker_failed); the status is shown once in the OUTPUT header
    lines = []
    marker_failed = False
    for line in output.splitlines():
        stripped = line.strip()
        if stripped in ("OUTPUT:SUCCESS", "OUTPUT:FAILURE"):
            marker_failed = stripped == "OUTPUT:FAILURE"
            continue
        lines.append(stripped[len("DETAIL:"):] if stripped.startswith("DETAIL:") else line)
    return "\n".join(lines), marker_failed


def require_dhcpv6_testbed_enabled():
    if tdkbE2EUtility.dhcpv6_testbed_enable != "True":
        raise RuntimeError(
            "DHCPv6 testbed is disabled"
        )


def configured_integer(key, minimum=1, maximum=None):
    # Function Name: Configured Integer
    # Syntax      : configured_integer(key, minimum=1, maximum=None)
    # Description : Read a bounded integer from the parsed device configuration.
    # Parameters  : key, minimum, maximum
    # Return Value: Function result
    value = getattr(tdkbE2EUtility, key.lower(), "")
    value = str(value).strip() if value not in (None, "") else ""
    if not value:
        raise ValueError("Configure " + key + " in the active TDK device config")
    try:
        number = int(value)
    except ValueError as error:
        raise ValueError(f"Invalid {key}: expected an integer") from error
    if number < minimum or (maximum is not None and number > maximum):
        raise ValueError(f"Invalid {key}: value is outside the permitted range")
    return number


def run_dut_command(library, command, description=None):
    # Function Name: Run Dut Command
    # Syntax      : run_dut_command(library, command, description=None)
    # Description : Execute a DUT sysutil primitive, retaining its step for result reporting.
    # Parameters  : library, command, description
    # Return Value: Function result
    print(f"COMMAND [DUT]: {command}", flush=True)
    if description is None:
        step_obj = library.createTestStep("ExecuteCmd")
    else:
        step_obj = library.createTestStep("ExecuteCmd", description)

    result, details = doSysutilExecuteCommand(step_obj, command)
    print(f"OUTPUT [{result}]: {details}", flush=True)
    return step_obj, result, details


def create_result_step(library, description):
    # Function Name: Create Result Step
    # Syntax      : create_result_step(library, description)
    # Description : Initialize an executed primitive before saving a client-side result.
    # Parameters  : library, description
    # Return Value: Function result
    step_obj, result, details = run_dut_command(library, "true", description)
    if result != "SUCCESS":
        raise RuntimeError("Unable to initialize TDK result step: " + details)
    return step_obj


def get_tr181_value(step_obj, parameter):
    # Function Name: Get Tr181 Value
    # Syntax      : get_tr181_value(step_obj, parameter)
    # Description : Read a TR-181 value using the framework utility and log its result.
    # Parameters  : step_obj, parameter
    # Return Value: Function result
    print(f"TR181 GET: {parameter}", flush=True)
    result, value = getTR181Value(step_obj, parameter)
    print(f"TR181 GET OUTPUT [{result}]: {value}", flush=True)
    return result, value


def set_tr181_value(step_obj, parameter, value, value_type):
    # Function Name: Set Tr181 Value
    # Syntax      : set_tr181_value(step_obj, parameter, value, value_type)
    # Description : Set a TR-181 value using the framework utility and log its result.
    # Parameters  : step_obj, parameter, value, value_type
    # Return Value: Function result
    print(f"TR181 SET: {parameter} = {value} ({value_type})", flush=True)
    result, details = setTR181Value(step_obj, parameter, value, value_type)
    print(f"TR181 SET OUTPUT [{result}]: {details}", flush=True)
    return result, details


def read_tr181_parameter(library, parameter, mark_result=True, coerce_value=True):
    # Function Name: Read Tr181 Parameter
    # Syntax      : read_tr181_parameter(library, parameter, mark_result=True, coerce_value=True)
    # Description : Create a TR-181 read step, retaining each test's reporting convention.
    # Parameters  : library, parameter, mark_result, coerce_value
    # Return Value: Function result
    step_obj = library.createTestStep("TDKB_TR181Stub_Get")
    result, value = get_tr181_value(step_obj, parameter)
    value = str(value).strip() if coerce_value else value.strip()
    if mark_result:
        step_obj.setResultStatus("SUCCESS" if result == "SUCCESS" else "FAILURE")
    return step_obj, result, value


def status_text(ok):
    # Function Name: Status Text
    # Syntax      : status_text(ok)
    # Description : Translate a utility check to the framework result status.
    # Parameters  : ok
    # Return Value: Function result
    return "SUCCESS" if ok else "FAILURE"


def in_network(prefix, network):
    # Function Name: In Network
    # Syntax      : in_network(prefix, network)
    # Description : Check a runtime delegated prefix against the configured IPv6 pool.
    # Parameters  : prefix, network
    # Return Value: Function result
    try:
        return ipaddress.IPv6Network(prefix.strip(), strict=False).subnet_of(network)
    except (ValueError, TypeError) as error:
        print(f"Invalid delegated prefix: {error}")
        return False


def read_prefix_metrics(library, when, step=1):
    # Function Name: Read Prefix Metrics
    # Syntax      : read_prefix_metrics(library, when, step=1)
    # Description : Read and report delegated prefix metrics, returning the next step number.
    # Parameters  : library, when, step
    # Return Value: ing the next step number
    parameters = (
        ("prefix", configured("DHCPV6_PD_PREFIX_PARAM")),
        ("preferred lifetime", configured("DHCPV6_PD_PREFERRED_LIFETIME_PARAM")),
        ("valid lifetime", configured("DHCPV6_PD_VALID_LIFETIME_PARAM")),
    )
    values = {}
    all_reads_ok = True
    for label, parameter in parameters:
        print(f"\nTEST STEP {step}: Read delegated {label} {when}.")
        print(f"EXPECTED RESULT {step}: {label.capitalize()} is available through TR-181.")
        step_obj = library.createTestStep("TDKB_TR181Stub_Get")
        result, value = get_tr181_value(step_obj, parameter)
        read_ok = result == "SUCCESS" and bool(value.strip())
        print(f"ACTUAL RESULT {step}: {result} ({value})")
        print(f"[TEST EXECUTION RESULT] : {status_text(read_ok)}\n")
        step_obj.setResultStatus(status_text(read_ok))
        step += 1
        all_reads_ok = all_reads_ok and read_ok
        values[label] = value.strip()
    if not all_reads_ok:
        return False, values, step
    try:
        values["network"] = ipaddress.IPv6Network(values["prefix"], strict=False)
        values["preferred lifetime"] = int(values["preferred lifetime"])
        values["valid lifetime"] = int(values["valid lifetime"])
    except ValueError as error:
        print(f"Invalid delegated prefix metrics: {error}")
        return False, values, step
    values["valid"] = values["preferred lifetime"] > 0 and values["valid lifetime"] > 0
    return values["valid"], values, step


def configured(key):
    # Function Name: Read Required Configuration
    # Syntax      : configured(key)
    # Description : Returns a populated value from the parsed device configuration.
    # Parameters  : key - option name
    # Return Value: configured value or raises ValueError
    value = getattr(tdkbE2EUtility, key.lower(), "")
    value = str(value).strip() if value not in (None, "") else ""
    if not value:
        raise ValueError("Configure " + key + " in the active TDK device config")
    return value


def capture_paths(test_name, *sources):
    # Function Name: Build Runtime Capture Paths
    # Syntax      : capture_paths(test_name, *sources)
    # Description : Derives unique capture, PID, log, and Packet Analyzer paths from device config.
    # Parameters  : Current test-case name and capture sources
    # Return Value: Mapping of capture source to its runtime paths
    test_id = re.sub(r"[^A-Za-z0-9_-]", "_", test_name).strip("_")
    if not test_id:
        raise ValueError("A valid test name is required to build capture paths")
    run_id = uuid.uuid4().hex
    analyzer_dir = configured("PACKET_ANALYZER_PCAP_DIR")
    source_configs = {
        "SIMULATOR": "SIMULATOR_PCAP_PATH",
        "DUT": "DUT_PCAP_PATH",
        "LAN": "ETHLAN_PCAP_PATH",
        "WLAN": "WLAN_PCAP_PATH",
    }
    if not sources:
        raise ValueError("At least one capture source is required")
    paths = {}
    for source in sources:
        if source not in source_configs:
            raise ValueError("Unsupported capture source: " + source)
        config_key = source_configs[source]
        configured_path = configured(config_key)
        base, extension = posixpath.splitext(configured_path)
        if extension.lower() != ".pcap":
            raise ValueError(config_key + " must specify a .pcap file")
        short_id = run_id[:8]
        filename = posixpath.basename(base) + "_" + test_id + "_" + short_id + extension
        pcap = base + "_" + short_id + extension
        paths[source] = {
            "pcap": pcap,
            "pid": pcap + ".pid",
            "log": pcap + ".log",
            "analyzer": posixpath.join(analyzer_dir, filename),
        }
    return paths


def clean_ssh_output(text):
    # Function Name: Clean SSH Output
    # Syntax      : clean_ssh_output(text)
    # Description : Removes the echoed command, host-key warnings, password prompts and scp progress lines.
    # Parameters  : Raw terminal output
    # Return Value: cleaned output string
    text = text.replace("\r", "")
    parts = re.split(r"__TDK_DHCPV6_RC__=%s\\n' \$\?", text, maxsplit=1)
    if len(parts) == 2:
        text = parts[1]
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if (
            not stripped
            or stripped.startswith("Warning: Permanently added")
            or re.search(r"\s\d+%\s", stripped)
            or re.fullmatch(r"\S+@\S+'s", stripped)
            or stripped.lower().endswith("password:")
        ):
            continue
        lines.append(stripped)
    return "\n".join(lines)


def ssh_device_name(host):
    # Function Name: Ssh Device Name
    # Syntax      : ssh_device_name(host)
    # Description : Identify the configured device receiving an SSH command.
    # Parameters  : host
    # Return Value: Function result
    names = []
    for key, name in (
        ("SIMULATOR_IP", "SIMULATOR"),
        ("PACKET_ANALYZER_IP", "PCAP ANALYZER"),
    ):
        value = getattr(tdkbE2EUtility, key.lower(), "")
        value = str(value).strip() if value not in (None, "") else ""
        if value == host:
            names.append(name)
    return " / ".join(names) or "SSH"


def run_ssh_command(host, username, password, port, command, inner_password=None, script_output=False):
    # Function Name: Run SSH Command
    # Syntax      : run_ssh_command(host, username, password, port, command, inner_password=None)
    # Description : Runs a command over SSH, printing the command and its cleaned output.
    #               inner_password answers prompts raised by a nested ssh/scp in the command.
    #               script_output hides the testbed script's OUTPUT:/DETAIL: markers when printing.
    # Parameters  : Connection values, remote shell command, optional nested password
    # Return Value: (success, output)
    print(f"COMMAND [{ssh_device_name(host)} {username}@{host}:{port}]: {command}", flush=True)
    ok, output = _ssh_exec(host, username, password, port, command, inner_password)
    output = clean_ssh_output(output)
    shown, shown_ok = output, ok
    if script_output:
        shown, marker_failed = script_output_text(output)
        shown_ok = ok and not marker_failed
    label = "SUCCESS" if shown_ok else "FAILURE"
    print(f"OUTPUT [{label}]:\n{shown}" if shown else f"OUTPUT [{label}]: (no output)", flush=True)
    return (shown_ok, shown) if script_output else (ok, output)


def connect_ssh_device(host, username, password, port):
    # Function Name: Connect Ssh Device
    # Syntax      : connect_ssh_device(host, username, password, port)
    # Description : Open a managed non-client SSH connection; callers must disconnect it.
    # Parameters  : host, username, password, port
    # Return Value: Function result
    device_names = []
    for key, name in (
        ("SIMULATOR_IP", "Simulator"),
        ("PACKET_ANALYZER_IP", "PCAP Analyzer"),
    ):
        value = getattr(tdkbE2EUtility, key.lower(), "")
        value = str(value).strip() if value not in (None, "") else ""
        if value == host:
            device_names.append(name)
    device_name = " / ".join(device_names) or "SSH device"
    destination = f"{device_name} [{username}@{host}:{port}]"
    session = pxssh.pxssh(options={
        "StrictHostKeyChecking": "no",
        "UserKnownHostsFile": "/dev/null",
        "PubkeyAuthentication": "no",
    })
    try:
        if not session.login(host, username, password or None, port=int(port), login_timeout=30):
            raise pxssh.ExceptionPxssh("SSH login did not establish a session")
    except (pxssh.ExceptionPxssh, pexpect.TIMEOUT, pexpect.EOF, ValueError) as error:
        print(f"SSH: Connection failed to {destination}: {error}", flush=True)
        session.close()
        raise
    print(f"SSH: Connected to {destination}", flush=True)
    return session


def connect_simulator():
    # Function Name: Connect Simulator
    # Syntax      : connect_simulator()
    # Description : Connect with the parsed Simulator credentials and SSH port.
    # Parameters  : None
    # Return Value: Function result
    return connect_ssh_device(
        configured("SIMULATOR_IP"),
        configured("SIMULATOR_USERNAME"),
        configured("SIMULATOR_PASSWORD"),
        configured_integer("SIMULATOR_SSH_PORT", maximum=65535),
    )


def disconnect_device(session):
    # Function Name: Disconnect Device
    # Syntax      : disconnect_device(session)
    # Description : Release a Simulator/Analyzer SSH session owned by the support utility.
    # Parameters  : session
    # Return Value: Function result
    if session.closed is False:
        try:
            session.logout()
        finally:
            session.close()


def _ssh_exec(host, username, password, port, command, inner_password=None):
    # Function Name: Ssh Exec
    # Syntax      : _ssh_exec(host, username, password, port, command, inner_password=None)
    # Description : Performs ssh exec.
    # Parameters  : host, username, password, port, command, inner_password
    # Return Value: Function result
    session = None
    try:
        session = connect_ssh_device(host, username, password, port)
        session.sendline(command + "; printf '\\n__TDK_DHCPV6_RC__=%s\\n' $?")
        if inner_password is None:
            session.prompt(timeout=120)
            output = session.before.decode("utf-8", "replace")
        else:
            output = ""
            password_prompts = 0
            while True:
                outcome = session.expect([
                    r"(?i)are you sure you want to continue connecting",
                    r"(?i)password:",
                    session.PROMPT,
                ], timeout=120)
                output += session.before.decode("utf-8", "replace")
                if outcome == 0:
                    session.sendline("yes")
                elif outcome == 1:
                    password_prompts += 1
                    if password_prompts > 1:
                        session.sendcontrol("c")
                        session.prompt(timeout=30)
                        return False, "Nested SSH authentication failed: " + output.strip()
                    session.sendline(inner_password)
                else:
                    break
    except (pxssh.ExceptionPxssh, pexpect.TIMEOUT, pexpect.EOF) as error:
        return False, str(error)
    finally:
        if session is not None:
            disconnect_device(session)
    marker = "__TDK_DHCPV6_RC__="
    if marker not in output:
        return False, output.strip()
    body, result = output.rsplit(marker, 1)
    try:
        status = int(result.strip().splitlines()[0])
    except (ValueError, IndexError):
        return False, output.strip()
    return status == 0, body.strip()


def client_sysctl_get(interface, key, source="LAN"):
    # Function Name: Get Client IPv6 Sysctl
    # Syntax      : client_sysctl_get(interface, key, source="LAN")
    # Description : Reads net.ipv6.conf.<interface>.<key> through the client testbed script.
    # Parameters  : interface, IPv6 sysctl key, source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    return run_client_operation("ipv6_sysctl_get", interface, key, source=source, sudo=False)


def client_sysctl_set(interface, settings, source="LAN"):
    # Function Name: Set Client IPv6 Sysctl
    # Syntax      : client_sysctl_set(interface, settings, source="LAN")
    # Description : Writes up to two net.ipv6.conf.<interface> settings in one call.
    # Parameters  : interface, settings - ((key, value), ...), source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    if not 0 < len(settings) <= 2:
        raise ValueError("One or two sysctl settings are required")
    flattened = [str(item) for pair in settings for item in pair]
    return run_client_operation(
        "ipv6_sysctl_set", interface, *flattened, source=source, sudo=False,
    )


def client_ipv6_settings(interface, source="LAN"):
    # Function Name: Get Client IPv6 Settings
    # Syntax      : client_ipv6_settings(interface, source="LAN")
    # Description : Reads accept_dad, accept_ra and autoconf for the interface.
    # Parameters  : interface, source - LAN or WLAN
    # Return Value: (success, "accept_dad,accept_ra,autoconf", exit_status)
    return run_client_operation("ipv6_settings", interface, source=source, sudo=False)


def client_global_addresses(interface, oneline=False, source="LAN"):
    # Function Name: Get Client Global Addresses
    # Syntax      : client_global_addresses(interface, oneline=False, source="LAN")
    # Description : Lists global-scope IPv6 addresses on the client interface.
    # Parameters  : interface, oneline - use ip -o output, source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    arguments = (interface, "oneline") if oneline else (interface,)
    return run_client_operation(
        "ipv6_global_addresses", *arguments, source=source, sudo=False,
    )


def client_default_route(interface, source="LAN"):
    # Function Name: Get Client Default Route
    # Syntax      : client_default_route(interface, source="LAN")
    # Description : Lists the IPv6 default route on the client interface.
    # Parameters  : interface, source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    return run_client_operation("ipv6_default_route", interface, source=source, sudo=False)


def client_route_get(target, source_address, interface, source="LAN"):
    # Function Name: Get Route To IPv6 Target
    # Syntax      : client_route_get(target, source_address, interface, source="LAN")
    # Description : Resolves the selected IPv6 route for a target and source address.
    # Parameters  : Target, source address, interface, and client source
    # Return Value: (success, output, exit_status)
    return run_client_operation(
        "ipv6_route_get", target, source_address, interface,
        source=source, sudo=False,
    )


def client_flush_global_addresses(interface, source="LAN"):
    # Function Name: Flush Client Global Addresses
    # Syntax      : client_flush_global_addresses(interface, source="LAN")
    # Description : Removes global-scope IPv6 addresses from the client interface.
    # Parameters  : interface, source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    return run_client_operation(
        "ipv6_flush_global_addresses", interface, source=source, sudo=False,
    )


def client_refresh_network(interface, source="LAN"):
    # Function Name: Refresh Client Network
    # Syntax      : client_refresh_network(interface, source='LAN')
    # Description : Refreshes the LAN or WLAN network through the configured testbed shell script.
    # Parameters  : interface, source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    operation = "refresh_lan_network" if source == "LAN" else "refresh_wifi_network"
    return run_client_operation(
        operation, interface, source=source, sudo=True,
    )


def client_router_solicit(interface, source="LAN", retries=1):
    # Function Name: Send Client Router Solicitation
    # Syntax      : client_router_solicit(interface, source="LAN", retries=1)
    # Description : Runs rdisc6; a timeout (output starting with TIMEOUT) is retried.
    # Parameters  : interface, source - LAN or WLAN, retries after a timeout
    # Return Value: (success, output, exit_status)
    result = run_client_operation("ipv6_router_solicit", interface, source=source, sudo=False)
    for _ in range(retries):
        if result[0] or not result[1].startswith("TIMEOUT"):
            break
        print(f"Router Solicitation on {interface} timed out; retrying", flush=True)
        result = run_client_operation("ipv6_router_solicit", interface, source=source, sudo=False)
    return result


def client_wait_global_address(interface, seconds, source="LAN"):
    # Function Name: Wait for Client Global Address
    # Syntax      : client_wait_global_address(interface, seconds, source="LAN")
    # Description : Waits up to the given seconds for a usable global IPv6 address, in
    #               chunks of at most 10 seconds so each call stays under the SSH prompt timeout.
    # Parameters  : interface, seconds, source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    remaining = int(seconds)
    while True:
        chunk = max(1, min(10, remaining))
        result = run_client_operation(
            "ipv6_wait_global_address", interface, chunk, source=source, sudo=False,
        )
        if result[0]:
            return result
        remaining -= chunk
        if remaining <= 0:
            return False, f"No global IPv6 address on {interface} after {int(seconds)} seconds", 1


def ping_loss_ok(text):
    # Function Name: Check Ping Loss
    # Syntax      : ping_loss_ok(text)
    # Description : True only when the ping summary reports 0% packet loss with every packet received.
    # Parameters  : ping summary text
    # Return Value: boolean
    text = str(text or "")
    loss = re.search(r"(\d+(?:\.\d+)?)% packet loss", text)
    counts = re.search(r"(\d+) packets transmitted, (\d+) (?:packets )?received", text)
    if not loss or float(loss.group(1)) != 0:
        return False
    return not counts or counts.group(1) == counts.group(2)


def client_ping_loss(target, source="LAN", count=3, ping_source=""):
    # Function Name: Ping From Client
    # Syntax      : client_ping_loss(target, source="LAN", count=3, ping_source="")
    # Description : Sends IPv6 pings and returns the packet-loss summary line.
    # Parameters  : target, source - LAN or WLAN; count and optional source/interface
    # Return Value: (success, output, exit_status)
    if not isinstance(count, int) or not 1 <= count <= 20:
        raise ValueError("Ping count must be an integer from 1 to 20")
    arguments = (target, str(count))
    if ping_source:
        arguments += (ping_source,)
    return run_client_operation(
        "ipv6_ping_loss", *arguments, source=source, sudo=False,
    )


def client_tool_available(tool, source="LAN"):
    # Function Name: Check Client Tool
    # Syntax      : client_tool_available(tool, source="LAN")
    # Description : Reports the path of a tool installed on the client.
    # Parameters  : tool, source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    return run_client_operation("tool_available", tool, source=source, sudo=False)


def wifi_link_status(interface):
    # Function Name: Get Wi-Fi Link Status
    # Syntax      : wifi_link_status(interface)
    # Description : Returns iw link output from the WLAN client.
    # Parameters  : interface
    # Return Value: (success, output, exit_status)
    return run_client_operation("wifi_link_status", interface, source="WLAN", sudo=False)


def wifi_profile_uuid(interface):
    # Function Name: Get Wi-Fi Profile UUID
    # Syntax      : wifi_profile_uuid(interface)
    # Description : Returns the active NetworkManager profile UUID of the WLAN client interface.
    # Parameters  : interface
    # Return Value: (success, output, exit_status)
    return run_client_operation("wifi_profile_uuid", interface, source="WLAN", sudo=False)


def wifi_profile_ipv6_method(profile_uuid):
    # Function Name: Get Wi-Fi Profile IPv6 Method
    # Syntax      : wifi_profile_ipv6_method(profile_uuid)
    # Description : Returns ipv6.method of a NetworkManager profile on the WLAN client.
    # Parameters  : profile_uuid
    # Return Value: (success, output, exit_status)
    return run_client_operation(
        "wifi_profile_ipv6_method", profile_uuid, source="WLAN", sudo=False,
    )


def start_client_capture(interface, paths, capture_filter="icmp6", source="LAN"):
    # Function Name: Start Client Capture
    # Syntax      : start_client_capture(interface, paths, capture_filter="icmp6")
    # Description : Starts tcpdump on an E2E client and records its PID.
    # Parameters  : Client interface, capture_paths entry, and tcpdump filter
    # Return Value: (success, output, exit_status)
    pcap = paths.get("pcap")
    pid_file = paths.get("pid")
    if not interface or not pcap or not pid_file or not capture_filter:
        return False, "Interface, PCAP, PID path, and filter are required", 255
    log_file = paths.get("log") or pcap + ".log"
    return run_client_operation(
        "capture_start", interface, pcap, pid_file, log_file, capture_filter,
        source=source, sudo=False,
    )


def stop_client_capture(paths, source="LAN"):
    # Function Name: Stop Client Capture
    # Syntax      : stop_client_capture(paths)
    # Description : Verifies the PID/PCAP identity, sends SIGINT, and waits for exit
    #               with a bounded SIGKILL fallback.
    # Parameters  : Capture paths returned by capture_paths
    # Return Value: (success, output, exit_status)
    pid_file = paths.get("pid")
    if not pid_file:
        return False, "Capture PID path is required", 255
    if not paths.get("pcap"):
        return False, "Capture PCAP path is required", 255
    return run_client_operation(
        "capture_stop", pid_file, paths["pcap"], source=source, sudo=False,
    )


def cleanup_client_capture(paths, source="LAN"):
    # Function Name: Remove Client Capture Files
    # Syntax      : cleanup_client_capture(paths)
    # Description : Removes client PCAP, PID, and log files from one capture_paths entry.
    # Parameters  : Capture paths returned by capture_paths
    # Return Value: (success, output, exit_status)
    pcap = paths.get("pcap")
    pid_file = paths.get("pid")
    if not pcap or not pid_file:
        return False, "Capture PCAP and PID paths are required", 255
    log_file = paths.get("log") or (pcap + ".log")
    return run_client_operation(
        "capture_cleanup", pcap, pid_file, log_file, source=source, sudo=False,
    )


def analyzer_connection():
    # Function Name: Packet Analyzer Connection
    # Syntax      : analyzer_connection()
    # Description : Returns the configured Packet Analyzer SSH connection values.
    # Parameters  : None
    # Return Value: (host, username, password, port)
    return (
        configured("PACKET_ANALYZER_IP"),
        configured("PACKET_ANALYZER_USERNAME"),
        configured("PACKET_ANALYZER_PASSWORD"),
        configured("PACKET_ANALYZER_SSH_PORT"),
    )


def fetch_to_analyzer(source, remote_path, analyzer_path, source_ip=""):
    # Function Name: Fetch Capture to Packet Analyzer
    # Syntax      : fetch_to_analyzer(source, remote_path, analyzer_path, source_ip="")
    # Description : Logs in to the Packet Analyzer and pulls one pcap from the capture source with scp.
    # Parameters  : source (SIMULATOR/DUT/LAN/WLAN), source pcap path,
    #               destination path on the Analyzer, optional runtime source IP
    # Return Value: (success, details)
    if source not in ("SIMULATOR", "DUT", "LAN", "WLAN"):
        return False, "Unsupported PCAP source: " + source
    if source == "DUT" and not source_ip:
        return False, "DUT PCAP retrieval requires the runtime LAN gateway IP"
    host = source_ip or configured(source + "_IP")
    username = configured(source + "_USERNAME")
    # The DUT login never prompts for a password, so no nested password is answered for it
    password = None if source == "DUT" else configured(source + "_PASSWORD")
    port = configured(source + "_SSH_PORT")
    command = (
        f"scp -P {port} -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null"
        f" -o PubkeyAuthentication=no {username}@{host}:{remote_path}"
        f" {shlex.quote(analyzer_path)} && ls -l {shlex.quote(analyzer_path)}"
    )
    ok, output = run_ssh_command(*analyzer_connection(), command, inner_password=password)
    print(f"FETCH {source} -> ANALYZER: {'SUCCESS' if ok else 'FAILURE'} ({output})", flush=True)
    return ok, output


def analyze_capture(
    analyzer_path, mode, expected_prefix="", expected_pool="",
    forbid_release=False, require_rs=False, after_epoch=None,
    expected_router_lifetime=None, options=None, expected_sources=None,
    expected_target="",
):
    # Function Name: Analyze DHCPv6 Capture
    # Syntax      : analyze_capture(analyzer_path, mode, expected_prefix="", expected_pool="")
    # Description : Decodes a pcap already on the Packet Analyzer with the installed analyzer tool.
    # Parameters  : Path, mode, expectations, and optional DUT-clock cutoff
    # Return Value: (success, JSON result)
    tool_path = configured("PACKET_ANALYZER_TOOL_LOCATION")
    command = f"python3 {shlex.quote(tool_path)} --pcap {shlex.quote(analyzer_path)} --mode {shlex.quote(mode)}"
    if expected_prefix:
        command += f" --expected-prefix {shlex.quote(expected_prefix)}"
    if expected_pool:
        command += f" --expected-pool {shlex.quote(expected_pool)}"
    if forbid_release:
        command += " --forbid-release"
    if require_rs:
        command += " --require-rs"
    if after_epoch is not None:
        command += f" --after-epoch {shlex.quote(str(after_epoch))}"
    if expected_router_lifetime is not None:
        command += f" --expected-router-lifetime {shlex.quote(str(expected_router_lifetime))}"
    for source in expected_sources or ():
        command += f" --expected-source {shlex.quote(str(source))}"
    if expected_target:
        command += f" --expected-target {shlex.quote(str(expected_target))}"
    option_names = {
        "expected-router-lifetime": "--expected-router-lifetime",
        "max-ra-interval": "--max-ra-interval",
        "ra-router-lifetime": "--ra-router-lifetime",
        "expected-managed": "--expected-managed",
        "expected-other": "--expected-other",
    }
    for name, value in (options or {}).items():
        if name not in option_names:
            return False, "Unsupported Packet Analyzer option: " + name
        command += f" {option_names[name]} {shlex.quote(str(value))}"
    ok, output = run_ssh_command(*analyzer_connection(), command)
    # The analyzer exits non-zero when the check fails but still prints its JSON,
    # and the SSH echo of the long command can precede it, so parse the JSON line first.
    result_line = next(
        (line.strip() for line in output.splitlines() if line.strip().startswith("{")),
        "",
    )
    if not result_line:
        return False, output
    try:
        result = parse_analyzer_report(result_line)
    except ValueError as error:
        return False, f"{error}; output={output}"
    # A valid failure report is retained even when the analyzer exits non-zero.
    return ok and result.get("passed") is True, json.dumps(result, sort_keys=True)


def installed_iana_addresses(output, pool):
    # Function Name: Installed Iana Addresses
    # Syntax      : installed_iana_addresses(output, pool)
    # Description : Return installed /128 IPv6 addresses within the configured IA_NA pool.
    # Parameters  : output, pool
    # Return Value: installed /128 IPv6 addresses within the configured IA_NA pool
    addresses = []
    for token in output.split():
        try:
            address = ipaddress.IPv6Interface(token)
        except ValueError:
            continue
        if address.network.prefixlen == 128 and address.ip in pool:
            addresses.append(str(address.ip))
    return addresses


def validate_radvd_profile(profile, interface, expected_prefix, expected_lifetime):
    # Function Name: Validate Radvd Profile
    # Syntax      : validate_radvd_profile(profile, interface, expected_prefix, expected_lifetime)
    # Description : Validate the selected interface and its own PIOs, ignoring comments.
    # Parameters  : profile, interface, expected_prefix, expected_lifetime
    # Return Value: Function result
    profile = re.sub(r"#.*", "", profile)
    interface_match = re.search(
        r"\binterface\s+" + re.escape(interface) + r"\s*\{", profile
    )
    if not interface_match:
        return False, "Configured radvd interface block was not found"
    start = interface_match.end()
    depth = 1
    end = start
    while end < len(profile) and depth:
        depth += (profile[end] == "{") - (profile[end] == "}")
        end += 1
    if depth:
        return False, "Configured radvd interface block is incomplete"
    body = profile[start:end - 1]
    prefixes = re.findall(r"\bprefix\s+(\S+)\s*\{([^{}]*)\}\s*;", body)
    directives = re.sub(r"\b[^{};]+\{[^{}]*\}\s*;", "", body)
    expected_network = ipaddress.IPv6Network(expected_prefix, strict=False)
    try:
        prefix_valid = bool(prefixes) and expected_network.prefixlen == 64 and all(
            ipaddress.IPv6Network(prefix, strict=False) == expected_network
            and re.search(r"\bAdvAutonomous\s+off\s*;", settings) is not None
            for prefix, settings in prefixes
        )
    except ValueError as error:
        return False, f"Invalid radvd PIO: {error}"
    lifetime_settings = dict(re.findall(
        r"\b(AdvDefaultLifetime|MaxRtrAdvInterval)\b\s*([^;]*);", directives
    ))
    lifetime_source = "AdvDefaultLifetime"
    try:
        if "AdvDefaultLifetime" in lifetime_settings:
            effective_lifetime = int(lifetime_settings["AdvDefaultLifetime"].strip())
        else:
            max_interval = Decimal(lifetime_settings.get("MaxRtrAdvInterval", "600").strip())
            if not max_interval.is_finite() or max_interval <= 0:
                return False, "Invalid radvd MaxRtrAdvInterval"
            # radvd defaults to 3 * MaxRtrAdvInterval, with a minimum of 1 second.
            effective_lifetime = max(1, int(3 * max_interval))
            lifetime_source = "radvd default (3 * MaxRtrAdvInterval)"
    except (ValueError, InvalidOperation) as error:
        return False, f"Invalid radvd lifetime configuration: {error}"
    checks = {
        "advertising enabled": re.search(r"\bAdvSendAdvert\s+on\s*;", directives) is not None,
        "M flag": re.search(r"\bAdvManagedFlag\s+on\s*;", directives) is not None,
        "O flag": re.search(r"\bAdvOtherConfigFlag\s+on\s*;", directives) is not None,
        "router lifetime": expected_lifetime > 0 and effective_lifetime == expected_lifetime,
        "PIO prefix and autonomous flag": prefix_valid,
    }
    details = {
        **checks,
        "effective_router_lifetime": effective_lifetime,
        "expected_router_lifetime": expected_lifetime,
        "router_lifetime_source": lifetime_source,
    }
    return all(checks.values()), json.dumps(details, sort_keys=True)


def evaluate_wan_ra_state(address_output, route_output, report, pool, expected_prefix, interface):
    # Function Name: Evaluate Wan Ra State
    # Syntax      : evaluate_wan_ra_state(address_output, route_output, report, pool, expected_prefix, interface)
    # Description : Match usable WAN addresses and an RA route to the captured router.
    # Parameters  : address_output, route_output, report, pool, expected_prefix, interface
    # Return Value: Function result
    try:
        analysis = json.loads(report)
    except (TypeError, ValueError) as error:
        return False, f"Invalid WAN RA Analyzer JSON: {error}; report={report}"
    if not isinstance(analysis, dict) or analysis.get("passed") is not True:
        return False, f"WAN RA Analyzer did not report success: {report}"
    sources = analysis.get("router_sources")
    if not isinstance(sources, list) or not sources:
        return False, f"Analyzer returned no router sources: {report}"
    try:
        routers = {ipaddress.IPv6Address(source) for source in sources}
    except (TypeError, ValueError) as error:
        return False, f"Invalid RA router source: {error}"
    prefix = ipaddress.IPv6Network(expected_prefix, strict=False)
    addresses = []
    for token in address_output.split():
        if "/" not in token:
            continue
        try:
            addresses.append(ipaddress.IPv6Interface(token))
        except ValueError as error:
            return False, f"Invalid WAN address: {error}"
    installed = installed_iana_addresses(address_output, pool)
    no_slaac = bool(addresses) and all(
        address.ip not in prefix or address.network.prefixlen == 128
        for address in addresses
    )
    route_valid = False
    for route in route_output.split(";"):
        fields = route.split()
        if not fields or fields[0] != "default":
            continue
        try:
            gateway = ipaddress.IPv6Address(fields[fields.index("via") + 1].split("%", 1)[0])
            device = fields[fields.index("dev") + 1]
            protocol = fields[fields.index("proto") + 1]
        except (ValueError, IndexError):
            continue
        route_valid = route_valid or (
            gateway.is_link_local and gateway in routers
            and device == interface and protocol == "ra"
        )
    checks = (
        ("Usable pool-matching /128 WAN address is installed", bool(installed)),
        ("No non-/128 address was formed from the A=0 PIO", no_slaac),
        ("WAN default route uses a captured link-local router and proto ra", route_valid),
    )
    return all(ok for _, ok in checks), "\n".join(
        f"{'PASS' if ok else 'FAIL'}: {name}" for name, ok in checks
    )


def evaluate_iana_report(report, installed_addresses):
    # Function Name: Evaluate Iana Report
    # Syntax      : evaluate_iana_report(report, installed_addresses)
    # Description : Validate an IA_NA Analyzer report against the installed WAN addresses.
    # Parameters  : report, installed_addresses
    # Return Value: Function result
    try:
        analysis = parse_analyzer_report(report)
    except ValueError as error:
        return False, str(error)
    addresses = analysis.get("addresses_or_prefixes", [])
    if not isinstance(addresses, list) or not all(
        isinstance(address, str) for address in addresses
    ):
        return False, f"Analyzer returned invalid IA_NA addresses: {addresses}"
    try:
        reply_addresses = [str(ipaddress.IPv6Address(address)) for address in addresses]
    except ValueError:
        return False, f"Analyzer returned invalid IA_NA addresses: {addresses}"
    checks = (
        ("Solicit/Advertise/Request/Reply sequence is present",
         analysis.get("exchange_present") is True),
        ("Client requests IA_NA", analysis.get("request_has_ia") is True),
        ("Reply contains an IA_NA address", bool(reply_addresses)),
        ("Reply addresses match the configured pool",
         analysis.get("expected_network_match") is True),
        ("Preferred and valid lifetimes are positive",
         analysis.get("positive_lifetimes") is True),
        ("A Reply address is installed as /128 on the DUT WAN interface",
         bool(set(reply_addresses).intersection(installed_addresses))),
    )
    return format_capture_checks(analysis, checks, "IA_NA addresses")


def parse_analyzer_report(report):
    # Function Name: Parse Analyzer Report
    # Syntax      : parse_analyzer_report(report)
    # Description : Require an Analyzer JSON object rather than accepting malformed results.
    # Parameters  : report
    # Return Value: Function result
    try:
        analysis = json.loads(report)
    except (TypeError, ValueError) as error:
        raise ValueError(f"Analyzer did not return valid JSON: {report}") from error
    if not isinstance(analysis, dict):
        raise ValueError(f"Analyzer did not return a JSON object: {report}")
    return analysis


def summarize_capture_result(report):
    try:
        analysis = parse_analyzer_report(report)
    except ValueError as error:
        return "Analyzer report is unavailable: " + str(error)

    mode = analysis.get("mode", "unknown")
    if mode == "dad_and_no_ia_pd":
        targets = analysis.get("dad_probe_targets")
        defended = analysis.get("defended_targets")
        ia_pd_present = analysis.get("ia_pd_present")
        summary = [
            f"Analyzer result: {'PASS' if analysis.get('passed') is True else 'FAIL'}",
        ]
        if isinstance(targets, list):
            summary.append(
                f"DAD Neighbor Solicitation check: "
                f"{'PASS' if targets else 'FAIL'} "
                f"({len(targets)} unique target(s) found)"
            )
            if targets:
                summary.append(
                    "DAD target addresses: "
                    + ", ".join(str(target) for target in targets)
                )
        else:
            summary.append("DAD Neighbor Solicitation check: UNKNOWN (targets not reported)")
        if isinstance(defended, list):
            summary.append(
                "Neighbor Advertisement defense check: "
                + (
                    "FAIL (probed targets defended: "
                    + ", ".join(str(target) for target in defended)
                    + ")"
                    if defended
                    else "PASS (no probed target was defended)"
                )
            )
        else:
            summary.append("Neighbor Advertisement defense check: UNKNOWN (targets not reported)")
        if ia_pd_present is False:
            summary.append("IA_PD option check: PASS (option absent)")
        elif ia_pd_present is True:
            summary.append("IA_PD option check: FAIL (option present)")
        else:
            summary.append("IA_PD option check: UNKNOWN (result not reported)")
        if "error" in analysis:
            summary.append("Analyzer error: " + str(analysis["error"]))
        return "\n".join(summary)

    def readable_value(key, value):
        if isinstance(value, bool):
            return "yes" if value else "no"
        if value is None:
            return "not reported"
        if key == "message_types" and isinstance(value, list):
            names = {
                1: "Solicit", 2: "Advertise", 3: "Request", 4: "Confirm",
                5: "Renew", 6: "Rebind", 7: "Reply", 8: "Release",
                9: "Decline", 10: "Reconfigure", 11: "Information-Request",
                12: "Relay-Forward", 13: "Relay-Reply",
            }
            return " -> ".join(
                names.get(message_type, f"unknown type {message_type}")
                for message_type in value
            ) if value else "none"
        if key == "lifetimes" and isinstance(value, list):
            if not value:
                return "none reported"
            if all(
                isinstance(item, (list, tuple)) and len(item) == 2
                for item in value
            ):
                return "; ".join(
                    f"preferred={item[0]}s, valid={item[1]}s"
                    for item in value
                )
        if isinstance(value, dict):
            return ", ".join(
                f"{name}={readable_value(name, item)}"
                for name, item in value.items()
            )
        if isinstance(value, list):
            if not value:
                return "none"
            if all(isinstance(item, dict) for item in value):
                return "\n" + "\n".join(
                    f"  {index}. {readable_value(key, item)}"
                    for index, item in enumerate(value, 1)
                )
            return ", ".join(readable_value(key, item) for item in value)
        return str(value)

    fields = {
        "ra": (
            ("advertisements", "RA count"),
            ("solicitations", "RS count"),
            ("prefixes", "captured PIOs"),
            ("expected_prefix_match", "expected prefix match"),
            ("router_lifetimes", "router lifetimes"),
            ("router_lifetime_valid", "router lifetimes valid"),
            ("rs_present", "RS present"),
        ),
        "ra_mo": (
            ("advertisements", "RA count"),
            ("flags", "M/O flags per RA"),
        ),
        "ra_pio": (
            ("advertisements", "RA count"),
            ("prefixes", "captured PIOs"),
            ("usable_prefixes", "usable PIOs"),
        ),
        "wan_ra_profile": (
            ("advertisements", "RA count"),
            ("managed_and_other_flags", "M/O flags valid"),
            ("router_lifetimes", "router lifetimes"),
            ("router_lifetime_valid", "router lifetime valid"),
            ("router_sources_valid", "router sources valid"),
            ("prefixes", "captured PIOs"),
            ("prefix_valid", "PIO profile valid"),
        ),
        "dad_and_no_ia_pd": (
            ("dad_probe_targets", "DAD probe targets"),
            ("defended_targets", "defended targets"),
            ("ia_pd_present", "IA_PD present"),
        ),
        "unsolicited_ra_interval": (
            ("unsolicited_advertisements", "unsolicited RA count"),
            ("router_solicitations", "RS count"),
            ("intervals", "observed RA intervals in seconds"),
            ("max_interval", "configured maximum interval"),
            ("interval_bounds_valid", "interval bounds valid"),
            ("ra_lifetimes", "router lifetimes"),
            ("ra_lifetimes_valid", "router lifetimes valid"),
        ),
        "dhcp_iana": (
            ("message_types", "DHCPv6 message types"),
            ("exchange_present", "complete exchange"),
            ("request_has_ia", "IA_NA requested"),
            ("addresses_or_prefixes", "IA_NA addresses"),
            ("lifetimes", "preferred/valid lifetimes"),
            ("expected_network_match", "expected pool match"),
            ("positive_lifetimes", "lifetimes positive"),
        ),
        "dhcp_pd": (
            ("message_types", "DHCPv6 message types"),
            ("exchange_present", "complete exchange"),
            ("request_has_ia", "IA_PD requested"),
            ("addresses_or_prefixes", "delegated prefixes"),
            ("lifetimes", "preferred/valid lifetimes"),
            ("expected_network_match", "expected pool match"),
            ("positive_lifetimes", "lifetimes positive"),
            ("release_check_required", "Release absence check required"),
            ("release_absent", "Release absent"),
        ),
        "dhcp_server_outage": (
            ("message_types", "DHCPv6 message types"),
            ("solicit_count", "Solicit count"),
            ("no_advertise_or_reply", "no Advertise or Reply"),
        ),
    }
    summary = [
        f"Analyzer result: {'PASS' if analysis.get('passed') is True else 'FAIL'}",
        f"Analysis mode: {mode}",
    ]
    for key, label in fields.get(mode, ()):
        if key in analysis:
            summary.append(f"{label}: {readable_value(key, analysis[key])}")
    if "error" in analysis:
        summary.append("Analyzer error: " + str(analysis["error"]))
    return "\n".join(summary)


def format_capture_checks(analysis, checks, label="Prefixes"):
    # Function Name: Format Capture Checks
    # Syntax      : format_capture_checks(analysis, checks, label='Prefixes')
    # Description : Format shared DHCP exchange diagnostics without changing pass criteria.
    # Parameters  : analysis, checks, label
    # Return Value: Function result
    details = [
        f"Observed message types: {analysis.get('message_types', [])}",
        f"{label}: {analysis.get('addresses_or_prefixes', [])}",
        f"Lifetimes: {analysis.get('lifetimes', [])}",
    ]
    details.extend(f"{'PASS' if passed else 'FAIL'}: {name}" for name, passed in checks)
    return all(passed for _, passed in checks), "\n".join(details)


def evaluate_pd_capture_report(report, source):
    # Function Name: Evaluate Pd Capture Report
    # Syntax      : evaluate_pd_capture_report(report, source)
    # Description : Evaluate the original source-specific prefix acquisition requirements.
    # Parameters  : report, source
    # Return Value: Function result
    try:
        analysis = parse_analyzer_report(report)
    except ValueError as error:
        return False, str(error)
    prefixes = analysis.get("addresses_or_prefixes", [])
    has_prefix = isinstance(prefixes, list) and bool(prefixes)
    if source == "SIMULATOR":
        checks = (
            ("Reply contains an IA_PD prefix", has_prefix),
            ("Prefix matches the configured pool",
             has_prefix and analysis.get("expected_network_match") is True),
            ("Preferred and valid lifetimes are positive",
             analysis.get("positive_lifetimes") is True),
        )
    elif source == "DUT":
        checks = (
            ("Solicit/Advertise/Request/Reply sequence is present",
             analysis.get("exchange_present") is True),
            ("Request contains IA_PD", analysis.get("request_has_ia") is True),
            ("Reply contains an IA_PD prefix", has_prefix),
        )
    else:
        return False, f"Unsupported capture source: {source}"
    return format_capture_checks(analysis, checks)


def evaluate_bounce_report(report, require_no_release=True):
    # Function Name: Evaluate Bounce Report
    # Syntax      : evaluate_bounce_report(report, require_no_release=True)
    # Description : Evaluate prefix recovery, optionally enforcing absence of Release.
    # Parameters  : report, require_no_release
    # Return Value: Function result
    try:
        analysis = parse_analyzer_report(report)
    except ValueError as error:
        return False, str(error)
    checks = (
        ("Solicit/Advertise/Request/Reply sequence is present",
         analysis.get("exchange_present") is True),
        ("Request contains IA_PD", analysis.get("request_has_ia") is True),
        ("Reply contains an IA_PD prefix matching the pre-bounce prefix",
         bool(analysis.get("addresses_or_prefixes")) and analysis.get("expected_network_match") is True),
        ("Preferred and valid lifetimes are positive",
         analysis.get("positive_lifetimes") is True),
    )
    if require_no_release:
        checks += (("No DHCPv6 Release is present", analysis.get("release_absent") is True),)
    return format_capture_checks(analysis, checks)


def evaluate_outage_report(report):
    # Function Name: Evaluate Outage Report
    # Syntax      : evaluate_outage_report(report)
    # Description : Require repeated Solicit messages with no server response.
    # Parameters  : report
    # Return Value: Function result
    try:
        analysis = parse_analyzer_report(report)
        count = int(analysis.get("solicit_count", 0))
    except (ValueError, TypeError) as error:
        return False, f"Invalid outage Analyzer report: {error}"
    checks = (
        ("At least two Solicit messages were sent", count >= 2),
        ("No Advertise or Reply was received", analysis.get("no_advertise_or_reply") is True),
    )
    details = [
        f"Observed message types: {analysis.get('message_types', [])}",
        f"Solicit count: {analysis.get('solicit_count', 0)}",
    ]
    details.extend(f"{'PASS' if passed else 'FAIL'}: {name}" for name, passed in checks)
    return all(passed for _, passed in checks), "\n".join(details)


def cleanup_analyzer_capture(analyzer_path):
    # Function Name: Remove Analyzer Capture
    # Syntax      : cleanup_analyzer_capture(analyzer_path)
    # Description : Removes one DHCPv6 pcap from the Packet Analyzer.
    # Parameters  : pcap path on the Analyzer
    # Return Value: (success, details)
    if not re.fullmatch(r"[A-Za-z0-9_.-]+\.pcap", posixpath.basename(analyzer_path)):
        return False, "Invalid Analyzer cleanup filename"
    return run_ssh_command(*analyzer_connection(), "rm -f -- " + shlex.quote(analyzer_path))


def cleanup_simulator_capture(pid_file, files, stop=False):
    # Function Name: Clean Simulator Capture
    # Syntax      : cleanup_simulator_capture(pid_file, files, stop=False)
    # Description : Optionally stops the Simulator capture, then removes its files.
    # Parameters  : pid file, files to remove, stop flag
    # Return Value: True when every step succeeded
    all_ok = True
    if stop:
        print("Stopping the simulator packet capture.")
        all_ok = run_simulator_command("capture_stop", pid_file)[0] and all_ok
    print("Cleaning up the packet capture files on the simulator.")
    for remote_path in files:
        all_ok = run_simulator_command("cleanup_file", remote_path)[0] and all_ok
    return all_ok


def cleanup_analyzer_captures(*analyzer_paths):
    # Function Name: Clean Analyzer Captures
    # Syntax      : cleanup_analyzer_captures(*analyzer_paths)
    # Description : Prints one header and removes each pcap from the Packet Analyzer.
    # Parameters  : pcap paths on the Analyzer
    # Return Value: True when every removal succeeded
    print("Cleaning up the packet capture files on the analyzer.")
    all_ok = True
    for path in analyzer_paths:
        all_ok = cleanup_analyzer_capture(path)[0] and all_ok
    return all_ok


DUT_TRACE_FILE = "/nvram/dhcpv6_trace.log"


def dut_iana_address_command(interface):
    # Function Name: Dut Iana Address Command
    # Syntax      : dut_iana_address_command(interface)
    # Description : Build the DUT command that lists usable global WAN addresses.
    # Parameters  : interface
    # Return Value: Function result
    # Keep all usable addresses on one line for the sysutil output limit.
    if not isinstance(interface, str):
        raise ValueError("Interface must be a single interface name")
    try:
        interface_parts = shlex.split(interface)
    except ValueError as error:
        raise ValueError("Interface must be a single interface name") from error
    if len(interface_parts) != 1:
        raise ValueError("Interface must be a single interface name")
    interface = interface_parts[0]
    return (
        f"addresses=$(ip -6 -o addr show dev {shlex.quote(interface)} "
        "scope global 2>&1) || { printf '%s\\n' \"$addresses\"; exit 1; }; "
        "printf '%s\\n' \"$addresses\" "
        "| awk '!/tentative|dadfailed/{printf \"%s \",$4}'"
    )


def dut_capture_unit(pcap):
    # Function Name: DUT Capture Unit Name
    # Syntax      : dut_capture_unit(pcap)
    # Description : Derives a unique transient systemd unit name from the DUT pcap path.
    # Parameters  : DUT pcap path
    # Return Value: unit name string
    return posixpath.splitext(posixpath.basename(pcap))[0]


def dut_capture_start_command(interface, pcap, capture_filter="udp portrange 546-547 or icmp6"):
    # Function Name: Build DUT Capture Start Command
    # Syntax      : dut_capture_start_command(interface, pcap)
    # Description : Starts tcpdump as a transient systemd unit. A tcpdump backgrounded from
    #               sysutil inherits the TDK agent's sockets and hangs later agent calls.
    #               -U writes each packet immediately so the pcap stays usable after SIGKILL.
    # Parameters  : DUT interface; DUT pcap path; optional tcpdump filter
    # Return Value: shell command string
    return (
        f"systemd-run --unit={dut_capture_unit(pcap)} tcpdump -U -i {interface}"
        f" -w {pcap} {shlex.quote(capture_filter)}"
    )


def dut_link_up_command(interface):
    # Function Name: Build DUT Link-Up Command
    # Syntax      : dut_link_up_command(interface)
    # Description : Brings the WAN link up and prints its DUT-clock epoch boundary.
    # Parameters  : DUT WAN interface
    # Return Value: shell command string
    return (
        "t=$(date +%s.%N);case $t in *N*) t=$(date +%s);;esac;"
        f"ip link set dev {interface} up && echo LINK_UP:$t"
    )


def dut_capture_check_command(pcap):
    # Function Name: Build DUT Capture Check Command
    # Syntax      : dut_capture_check_command(pcap)
    # Description : Prints RUNNING when the capture unit is active.
    # Parameters  : DUT pcap path
    # Return Value: shell command string
    return (
        f"systemctl is-active -q {dut_capture_unit(pcap)} && echo RUNNING || echo NOT_RUNNING"
    )


def dut_trace_command(pcap, tag):
    # Function Name: Build DUT Trace Command
    # Syntax      : dut_trace_command(pcap, tag)
    # Description : Appends a timestamped marker and the unit name to a reboot-persistent file.
    # Parameters  : DUT pcap path; short marker tag
    # Return Value: shell command string
    return (
        f"echo $(date +%F_%T) {tag} {dut_capture_unit(pcap)} >>{DUT_TRACE_FILE} && echo TRACED"
    )


def dut_stop_capture_command(pcap):
    # Function Name: Build DUT Capture Stop Command
    # Syntax      : dut_stop_capture_command(pcap)
    # Description : SIGKILLs the capture unit, clears its failed state, prints STOPPED once inactive.
    # Parameters  : DUT pcap path
    # Return Value: shell command string
    return (
        f"u={dut_capture_unit(pcap)};systemctl kill -s KILL $u;sleep 1;"
        "systemctl reset-failed $u;systemctl is-active -q $u || echo STOPPED"
    )


def dut_capture_cleanup_command(pcap):
    # Function Name: Build DUT Capture Cleanup Command
    # Syntax      : dut_capture_cleanup_command(pcap)
    # Description : Removes the DUT pcap file.
    # Parameters  : DUT pcap path
    # Return Value: shell command string
    return f"rm -f {pcap} && echo CLEANED"


def run_testbed_script(source, operation, *arguments):
    # Function Name: Run Testbed Script
    # Syntax      : run_testbed_script(source, operation, *arguments)
    # Description : Invoke a script already installed on the selected testbed device.
    # Parameters  : source, operation, *arguments
    # Return Value: Function result
    if source in ("LAN", "WLAN"):
        return run_client_operation(operation, *arguments, source=source, sudo=True)
    if source != "SIMULATOR":
        raise ValueError("Unsupported testbed script source: " + source)
    host = configured("SIMULATOR_IP")
    username = configured("SIMULATOR_USERNAME")
    password = configured("SIMULATOR_PASSWORD")
    port = configured_integer("SIMULATOR_SSH_PORT", maximum=65535)
    script_path = configured("SIMULATOR_SCRIPT_LOCATION")
    command = "sh " + shlex.quote(script_path) + " " + shlex.quote(operation)
    command += "".join(" " + shlex.quote(str(value)) for value in arguments)
    return run_ssh_command(host, username, password, port, command, script_output=True)


def run_client_operation(operation, *arguments, source="LAN", sudo=False):
    # Function Name: Run Client Operation
    # Syntax      : run_client_operation(operation, *arguments, source='LAN', sudo=False)
    # Description : Invoke a named operation of the LAN/WLAN testbed script in the active session.
    # Parameters  : operation, *arguments, source, sudo
    # Return Value: Function result

    if source not in ("LAN", "WLAN"):
        raise ValueError("Unsupported E2E operation source: " + source)
    script = getattr(tdkbE2EUtility, source.lower() + "_script", "")
    if not script or not operation:
        raise ValueError("A configured testbed script and operation are required")
    command = ("sudo " if sudo else "") + "sh " + shlex.quote(script)
    command += " " + shlex.quote(operation)
    command += "".join(" " + shlex.quote(str(value)) for value in arguments)
    raw = tdkbE2EUtility.executeCommand(command)
    if not isinstance(raw, str):
        return False, "Client framework execution failed: " + str(raw), 255
    output = raw.replace("\r\n", "\n").replace("\r", "\n").strip()
    status_line = output.split("\n", 1)[0].strip()
    ok = status_line != "FAILURE" and not status_line.startswith("FAILURE:")
    if not ok:
        if status_line == "FAILURE":
            output = output.partition("\n")[2].strip() or "FAILURE"
        else:
            output = output[len("FAILURE:"):].strip() or "FAILURE"
    if operation.startswith("capture_"):
        label = "SUCCESS" if ok else "FAILURE"
        print(f"COMMAND [{source}]: {command}", flush=True)
        print(f"OUTPUT [{label}]:\n{output}" if output else f"OUTPUT [{label}]: (no output)", flush=True)
    return ok, output, 0 if ok else 1


def run_simulator_command(operation, *arguments):
    # Function Name: Run Simulator Operation
    # Syntax      : run_simulator_command(operation, *arguments)
    # Description : Invokes the pre-installed restricted Simulator wrapper.
    # Parameters  : allowed wrapper operation and arguments
    # Return Value: (success, output)
    return run_testbed_script("SIMULATOR", operation, *arguments)


def validate_slaac_state(address_output, route_output, ra_result, delegated_prefix):
    # Function Name: Validate SLAAC Client State
    # Syntax      : validate_slaac_state(address_output, route_output, ra_result, delegated_prefix)
    # Description : Checks SLAAC address scope, PIO membership, and RA-derived default route.
    # Parameters  : Client address/route output, parsed RA result, delegated prefix
    # Return Value: (success, details)
    if not ra_result.get("passed") or not ra_result.get("router_sources"):
        return False, "Router Advertisement analysis is incomplete"
    router_source = ipaddress.IPv6Address(ra_result["router_sources"][0])
    if not router_source.is_link_local:
        return False, "RA source is not link-local"
    advertised = [
        ipaddress.IPv6Network(item["prefix"], strict=False)
        for item in ra_result.get("prefixes", [])
    ]
    delegated = ipaddress.IPv6Network(delegated_prefix, strict=False)
    address_valid = False
    for line in address_output.splitlines():
        fields = line.split()
        if "inet6" not in fields:
            continue
        index = fields.index("inet6")
        if index + 1 >= len(fields):
            continue
        try:
            interface = ipaddress.IPv6Interface(fields[index + 1])
        except ValueError:
            continue
        if (
            interface.ip in ipaddress.IPv6Network("2000::/3")
            and any(
                interface.ip in prefix and prefix.subnet_of(delegated)
                for prefix in advertised
            )
            and ("dynamic" in fields or "mngtmpaddr" in fields)
        ):
            address_valid = True
            break
    default_routes = [
        line.split()[2]
        for line in route_output.splitlines()
        if line.startswith("default via ") and len(line.split()) >= 3
    ]
    route_valid = False
    for route in default_routes:
        try:
            if ipaddress.IPv6Address(route.split("%", 1)[0]) == router_source:
                route_valid = True
                break
        except ValueError:
            continue
    return address_valid and route_valid, (
        f"SLAAC address valid={address_valid}; default route matches RA source={route_valid}"
    )


