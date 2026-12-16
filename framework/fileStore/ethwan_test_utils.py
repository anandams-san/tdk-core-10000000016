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
import ipaddress
import re
import time

from tdkbE2EUtility import (
    addStaticRoute,
    clientConnect,
    clientDisconnect,
    delStaticRoute,
    executeCommand,
    getConnectedSsidName,
    getLanIPAddress,
    wlanConnectWifiSsid,
)


# Function Name : extractGetValue
# Syntax      : extractGetValue(details)
# Description : Extracts the scalar value from a tdkb_e2e_Get response.
# Parameters  : details - response text containing NAME, VALUE, and TYPE fields.
# Return Value: Scalar value string, or an empty string when VALUE is absent.
def extractGetValue(details):
    if " VALUE:" not in str(details):
        return ""
    return str(details).split(" VALUE:", 1)[1].split(" TYPE:", 1)[0].strip()


# Function Name : isValidIPv4
# Syntax      : isValidIPv4(value, reject_special=False)
# Description : Checks an IPv4 address and optionally rejects unspecified,
#               loopback, and link-local addresses.
# Parameters  : value - candidate address; reject_special - reject non-lease
#               address classes when True.
# Return Value: True when the value is a valid accepted IPv4 address.
def isValidIPv4(value, reject_special=False):
    try:
        address = ipaddress.IPv4Address(str(value).strip())
        if reject_special and (
            address.is_unspecified or address.is_loopback or address.is_link_local
        ):
            return False
        return True
    except (ipaddress.AddressValueError, ValueError):
        return False


# Function Name : isUsableIPv4Gateway
# Syntax      : isUsableIPv4Gateway(value)
# Description : Validates a unicast IPv4 gateway, excluding unspecified,
#               loopback, link-local, multicast, and reserved addresses.
# Parameters  : value - candidate gateway address.
# Return Value: True when the address is usable as an IPv4 gateway.
def isUsableIPv4Gateway(value):
    if not isValidIPv4(value, reject_special=True):
        return False
    address = ipaddress.IPv4Address(str(value).strip())
    return not address.is_multicast and not address.is_reserved


# Function Name : parseIPv4List
# Syntax      : parseIPv4List(value)
# Description : Parses and validates a comma-separated IPv4 address list.
# Parameters  : value - comma-separated address text returned by TR-181.
# Return Value: A list of valid IPv4 address strings; empty if any entry is invalid.
def parseIPv4List(value):
    addresses = [entry.strip() for entry in str(value).split(",") if entry.strip()]
    if not addresses or not all(isValidIPv4(address) for address in addresses):
        return []
    return addresses


# Function Name : hasIPv4SubnetMatch
# Syntax      : hasIPv4SubnetMatch(address, routers, subnet_mask)
# Description : Checks whether the lease address and any supplied router share
#               a subnet according to a contiguous IPv4 subnet mask.
# Parameters  : address - leased IPv4 address; routers - validated router list;
#               subnet_mask - IPv4 subnet mask.
# Return Value: True when at least one router is in the lease address subnet.
def hasIPv4SubnetMatch(address, routers, subnet_mask):
    try:
        network = ipaddress.IPv4Network(
            str(address).strip() + "/" + str(subnet_mask).strip(),
            strict=False,
        )
        if str(network.netmask) != str(subnet_mask).strip():
             return False
        lease_address = ipaddress.IPv4Address(str(address).strip())
        return any(
            lease_address in network and ipaddress.IPv4Address(router) in network
            for router in routers
        )
    except (ipaddress.AddressValueError, ipaddress.NetmaskValueError, ValueError):
        return False


# Function Name : isValidLease
# Syntax      : isValidLease(values)
# Description : Validates DHCP lease address, mask, router, DNS, lease time,
#               server, and address/router subnet consistency.
# Parameters  : values - mapping with ip, mask, routers, dns, lease, and server.
# Return Value: True when all required lease values are valid and coherent.
def isValidLease(values):
    routers = parseIPv4List(values.get("IPRouters", ""))
    dns_servers = parseIPv4List(values.get("DNSServers", ""))
    try:
        lease_time = int(str(values.get("LeaseTimeRemaining", "")).strip())
    except ValueError:
        return False
    return (
        isValidIPv4(values.get("IPAddress", ""), True)
        and isValidIPv4(values.get("SubnetMask", ""))
        and routers
        and dns_servers
        and (lease_time == -1 or lease_time > 0)
        and isValidIPv4(values.get("DHCPServer", ""))
        and hasIPv4SubnetMatch(
            values.get("IPAddress", ""), routers, values.get("SubnetMask", "")
        )
    )


# Function Name : pingOutputIsSuccessful
# Syntax      : pingOutputIsSuccessful(output)
# Description : Verifies a three-packet ping summary reports three replies and
#               zero packet loss.
# Parameters  : output - complete ping text captured from the client command.
# Return Value: True when the required packet counts and loss are reported.
def pingOutputIsSuccessful(output):
    return bool(
        re.search(
            r"3 packets transmitted,\s*3 (?:packets )?received,\s*0% packet loss",
            str(output),
            re.IGNORECASE,
        )
    )


# Function Name : runRoutedPing
# Syntax      : runRoutedPing(client_type, interface, gateway, target,
#               wlan_interface, ssid_name, ssid_password, lan_interface)
# Description : Validates WLAN association when required, refreshes the wired
#               LAN address, adds and removes a host route, and captures a
#               client-interface-bound three-packet IPv4 ping.
# Parameters  : client_type - WLAN or LAN; interface - configured client
#               interface; gateway - DUT gateway; target - ping destination;
#               wlan_interface, ssid_name, ssid_password - WLAN association
#               configuration; lan_interface - configured wired client interface;
#               refresh_wlan - when True, always refresh and reconnect the
#               WLAN SSID (renewing client address state) before pinging.
# Return Value: (passed, details) where details includes the ping and cleanup
#               results. Route deletion and client disconnect are attempted
#               after every route-add attempt.
def runRoutedPing(
    client_type,
    interface,
    gateway,
    target,
    wlan_interface,
    ssid_name,
    ssid_password,
    lan_interface,
    refresh_wlan=True,
):
    client_status = clientConnect(client_type)
    if client_status != "SUCCESS":
        return False, "Client connection failed: %s" % client_status

    route_attempted = False
    route_status = ""
    ping_output = ""
    delete_status = "Not attempted"
    disconnect_status = "Not attempted"
    association_status = "SUCCESS"
    address_status = "SUCCESS"
    passed = False

    try:
        if client_type == "WLAN":
            connected_ssid = getConnectedSsidName(wlan_interface)
            if refresh_wlan or connected_ssid != ssid_name:
                session_close_status = clientDisconnect()
                if session_close_status in ("SUCCESS", "No active session"):
                    association_status = wlanConnectWifiSsid(
                        ssid_name, ssid_password, wlan_interface
                    )
                else:
                    association_status = (
                        "Could not close WLAN client session before reconnect: %s"
                        % session_close_status
                    )
                if association_status == "SUCCESS":
                    connected_ssid = getConnectedSsidName(wlan_interface)
            if connected_ssid != ssid_name:
                association_status = "Association verification failed: %s" % (
                    connected_ssid
                )
        elif client_type == "LAN":
            client_address = getLanIPAddress(lan_interface)
            if not isValidIPv4(client_address, reject_special=True):
                address_status = "Wired LAN address refresh/read failed"
        else:
            association_status = "Unsupported client type: %s" % client_type

        if association_status == "SUCCESS" and address_status == "SUCCESS":
            route_attempted = True
            route_status = addStaticRoute(target, gateway, interface, client_type)
            if "SUCCESS" in str(route_status).upper():
                command = "ping -4 -I %s -c 3 -W 1 %s" % (interface, target)
                wrapped_command = (
                    "output=$(%s 2>&1); printf 'OUTPUT:%%s\\n' \"$output\"" % command
                )
                ping_output = executeCommand(wrapped_command)
                passed = pingOutputIsSuccessful(ping_output)
    except Exception as error:
        ping_output = "Client check exception: %s" % error
    finally:
        try:
            if route_attempted:
                delete_status = delStaticRoute(
                    target, gateway, interface, client_type
                )
        except Exception as error:
            delete_status = "Route deletion exception: %s" % error
        try:
            disconnect_status = clientDisconnect()
        except Exception as error:
            disconnect_status = "Client disconnect exception: %s" % error

    passed = (
        passed
        and association_status == "SUCCESS"
        and address_status == "SUCCESS"
        and "SUCCESS" in str(route_status).upper()
        and "SUCCESS" in str(delete_status).upper()
        and disconnect_status in ("SUCCESS", "No active session")
    )
    details = (
        "association=%s; address=%s; route_add=%s; ping=%s; "
        "route_delete=%s; disconnect=%s"
        % (
            association_status,
            address_status,
            route_status,
            ping_output,
            delete_status,
            disconnect_status,
        )
    )
    return passed, details


# Function Name : runClientCommand
# Syntax      : runClientCommand(client_type, command)
# Description : Runs a command in the selected configured client SSH session
#               using the OUTPUT wrapper pattern from the Ethwan Wi-Fi sample.
# Parameters  : client_type - WLAN or LAN; command - client-side shell command.
# Return Value: (passed, output); passed indicates a client session and output
#               marker were available, not the command's process exit status.
def runClientCommand(client_type, command):
    client_status = clientConnect(client_type)
    if client_status != "SUCCESS":
        return False, "Client connection failed: %s" % client_status
    output = ""
    disconnect_status = ""
    try:
        wrapped_command = (
            "output=$(%s 2>&1); printf 'OUTPUT:%%s\\n' \"$output\"" % command
        )
        output = executeCommand(wrapped_command)
    except Exception as error:
        output = "Client command exception: %s" % error
    finally:
        try:
            disconnect_status = clientDisconnect()
        except Exception as error:
            disconnect_status = "Client disconnect exception: %s" % error
    passed = (
        isinstance(output, str)
        and output.strip() not in ("", "FAILURE")
        and not str(output).startswith("Client command exception:")
        and disconnect_status in ("SUCCESS", "No active session")
    )
    return passed, str(output)


# Function Name : pingFromClient
# Syntax      : pingFromClient(client_type, interface, target)
# Description : Pings a target directly from the selected client interface.
# Parameters  : client_type - WLAN or LAN; interface - client interface name;
#               target - destination IPv4 address.
# Return Value: (passed, output); passed requires three replies and zero loss.
def pingFromClient(client_type, interface, target):
    command = "ping -4 -I %s -c 3 -W 1 %s" % (interface, target)
    command_passed, output = runClientCommand(client_type, command)
    return command_passed and pingOutputIsSuccessful(output), output


# Function Name : runPostResetWlanPing
# Syntax      : runPostResetWlanPing(interface, target, wait_seconds)
# Description : Refreshes WLAN after reset, waits for it to settle, then pings
#               directly without reconnecting or adding a route.
# Parameters  : interface - WLAN client interface; target - destination IPv4
#               address; wait_seconds - delay after the Wi-Fi refresh.
# Return Value: (passed, details) containing refresh, wait, and ping results.
def runPostResetWlanPing(interface, target, wait_seconds):
    refresh_succeeded = False
    refresh_wait_completed = False
    ping_passed = False
    ping_output = ""
    refresh_output = ""

    try:
        command_passed, refresh_output = runClientCommand(
            "WLAN",
            "sudo sh /tdkbE2EClientScripts/tdkbE2E_wlan.sh refresh_wifi_network",
        )
        refresh_succeeded = (
            command_passed and "OUTPUT:SUCCESS" in str(refresh_output).upper()
        )
        if refresh_succeeded:
            time.sleep(wait_seconds)
            refresh_wait_completed = True
            ping_passed, ping_output = pingFromClient(
                "WLAN", interface, target
            )
        else:
            ping_output = "Skipped because refresh_wifi_network failed"
    except Exception as error:
        ping_output = "Post-reset WLAN ping exception: %s" % error

    passed = refresh_succeeded and refresh_wait_completed and ping_passed
    details = "wifi_refresh=%s; refresh_wait=%s; ping=%s" % (
        refresh_output,
        "%d seconds" % wait_seconds
        if refresh_wait_completed
        else "not completed",
        ping_output,
    )
    return passed, details


