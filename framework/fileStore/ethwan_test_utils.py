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

from tdkbE2EUtility import (
    clientDisconnect,
    verifyNetworkConnectivity as verifyE2ENetworkConnectivity,
    wlanConnectWifiSsid,
)


# Function Name : _verifyNetworkConnectivity
# Syntax      : _verifyNetworkConnectivity(source, gateway_ip, target_ip,
#               wlan_interface, ssid_name, ssid_password)
# Description : Connects WLAN to its configured SSID when requested, runs the
#               E2E host-connectivity check, and closes client sessions.
# Parameters  : source - WLAN or LAN; gateway_ip - route gateway;
#               target_ip - connectivity destination; wlan_interface,
#               ssid_name, ssid_password - WLAN association settings.
# Return Value: (passed, details) including association, connectivity, and
#               disconnect results.
def _verifyNetworkConnectivity(
    source, gateway_ip, target_ip, wlan_interface, ssid_name, ssid_password
):
    association_status = "Not required"
    association_disconnect_status = "Not required"
    if source == "WLAN":
        if not wlan_interface or not ssid_name or not ssid_password:
            return False, "WLAN interface, SSID, or password is not configured"
        association_status = wlanConnectWifiSsid(
            ssid_name, ssid_password, wlan_interface
        )
        association_disconnect_status = clientDisconnect()
        if (
            association_status != "SUCCESS"
            or association_disconnect_status not in ("SUCCESS", "No active session")
        ):
            return False, (
                "ssid_connect=%s; association_session_close=%s; "
                "connectivity=not attempted"
                % (association_status, association_disconnect_status)
            )

    status = verifyE2ENetworkConnectivity(
        target_ip, "PING_TO_HOST", "", gateway_ip, source
    )
    disconnect_status = clientDisconnect()
    passed = (
        str(status).strip().upper() == "SUCCESS"
        and disconnect_status in ("SUCCESS", "No active session")
    )
    return passed, (
        "ssid_connect=%s; connectivity=%s; client_disconnect=%s"
        % (
            association_status,
            status,
            disconnect_status,
        )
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
        isUsableIPv4Gateway(values.get("IPAddress", ""))
        and isValidIPv4(values.get("SubnetMask", ""))
        and routers
        and dns_servers
        and (lease_time == -1 or lease_time > 0)
        and isValidIPv4(values.get("DHCPServer", ""))
        and hasIPv4SubnetMatch(
            values.get("IPAddress", ""), routers, values.get("SubnetMask", "")
        )
    )


