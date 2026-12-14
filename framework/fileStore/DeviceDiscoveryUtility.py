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
import time
import tdkbE2EUtility
from tdkutility import getTR181Value

# Function Name : runClientCommand
# Syntax      : runClientCommand(command)
# Description : Runs a shell command in the active client session and reports its exit status
#               (the client must already be connected with tdkbE2EUtility.clientConnect)
# Parameters  : command - shell command
# Return Value: SUCCESS if the command exited with status 0, otherwise FAILURE
def runClientCommand(command):
    status = tdkbE2EUtility.executeCommand("%s && printf 'OUT%%s:SUCCESS' PUT || printf 'OUT%%s:FAILURE' PUT" % command)
    if isinstance(status, str) and "SUCCESS" in status:
        return "SUCCESS"
    return "FAILURE"


# Function Name : readClientCommand
# Syntax      : readClientCommand(command)
# Description : Runs a shell command in the active client session and returns its output
# Parameters  : command - shell command
# Return Value: Command output with surrounding whitespace removed, or empty string on failure
def readClientCommand(command):
    output = tdkbE2EUtility.executeCommand("printf 'OUT%%s:' PUT; %s" % command)
    if not isinstance(output, str) or output == "FAILURE":
        return ""
    return output.strip()


def _runLanScript(event, *arguments):
    if getattr(tdkbE2EUtility, "lan_os_type", None) != "UBUNTU":
        return "FAILURE\nOnly UBUNTU platform supported"
    lan_script = getattr(tdkbE2EUtility, "lan_script", None)
    if not lan_script:
        return "FAILURE\nLAN testbed script is not configured"

    command = "sudo sh %s %s" % (lan_script, event)
    if arguments:
        command = "%s %s" % (command, " ".join(str(argument) for argument in arguments))
    output = tdkbE2EUtility.executeCommand(command)
    if not isinstance(output, str):
        return "FAILURE\n%s" % output
    return output


def getLanConnectionProfile(interface):
    return _runLanScript("nmcli_get_connection_profile", interface)


def getLanConnectionProfileDetails(interface, setting):
    return _runLanScript(
        "nmcli_get_connection_profile_setting", interface, setting)


def getLanConnectionSettings(interface, settings):
    return _runLanScript(
        "nmcli_get_connection_settings", interface, settings)


def getLanDhcpOptions(interface):
    return _runLanScript("nmcli_get_dhcp_options", interface)


def modifyLanConnectionIPv4(interface, ipAddress, prefixLength, gateway, neverDefault=None):
    return _runLanScript(
        "nmcli_set_manual_ipv4", interface, ipAddress, prefixLength, gateway,
        neverDefault or "")


def activateLanConnection(interface):
    return _runLanScript("nmcli_activate_connection", interface)


def restoreLanConnectionDhcp(interface, neverDefault=None):
    return _runLanScript(
        "nmcli_restore_dhcp", interface, neverDefault or "")


def pingFromClientAddress(sourceAddress, destinationAddress):
    return _runLanScript(
        "ping_from_source_ip", sourceAddress, destinationAddress)


def _runWlanScript(event, *arguments):
    if getattr(tdkbE2EUtility, "wlan_os_type", None) != "UBUNTU":
        return "FAILURE\nOnly UBUNTU platform supported"
    wlan_script = getattr(tdkbE2EUtility, "wlan_script", None)
    if not wlan_script:
        return "FAILURE\nWLAN testbed script is not configured"

    command = "sudo sh %s %s" % (wlan_script, event)
    if arguments:
        command = "%s %s" % (command, " ".join(str(argument) for argument in arguments))
    output = tdkbE2EUtility.executeCommand(command)
    if not isinstance(output, str):
        return "FAILURE\n%s" % output
    return output


def getWlanConnectionProfile(interface):
    return _runWlanScript("nmcli_get_connection_profile", interface)


def getWlanConnectionProfileDetails(interface, setting):
    return _runWlanScript(
        "nmcli_get_connection_profile_setting", interface, setting)


def getWlanConnectionSettings(interface, settings):
    return _runWlanScript(
        "nmcli_get_connection_settings", interface, settings)


def getWlanDhcpOptions(interface):
    return _runWlanScript("nmcli_get_dhcp_options", interface)


def modifyWlanConnectionIPv4(interface, ipAddress, prefixLength, gateway, neverDefault=None):
    return _runWlanScript(
        "nmcli_set_manual_ipv4", interface, ipAddress, prefixLength, gateway,
        neverDefault or "")


def activateWlanConnection(interface):
    return _runWlanScript("nmcli_activate_connection", interface)


def restoreWlanConnectionDhcp(interface, neverDefault=None):
    return _runWlanScript(
        "nmcli_restore_dhcp", interface, neverDefault or "")


def pingWlanFromClientAddress(sourceAddress, destinationAddress):
    return _runWlanScript(
        "ping_from_source_ip", sourceAddress, destinationAddress)


# Function Name : getClientHostName
# Syntax      : getClientHostName()
# Description : Reads the host name of the connected client
# Parameters  : None
# Return Value: Client host name, or empty string if it cannot be read
def getClientHostName():
    return readClientCommand("hostname")


# Function Name : getClientInterfaceIPv4
# Syntax      : getClientInterfaceIPv4(interface)
# Description : Reads the first IPv4 address of a client interface without refreshing the interface
# Parameters  : interface - client interface name
# Return Value: IPv4 address string, or empty string if none is assigned
def getClientInterfaceIPv4(interface):
    return readClientCommand("ip -4 -o addr show dev %s | awk '{print $4}' | cut -d/ -f1 | head -1" % interface)


# Function Name : pingFromClient
# Syntax      : pingFromClient(destIp, interface)
# Description : Pings a destination from a client interface
# Parameters  : destIp - destination IPv4 address
#               interface - client interface name
# Return Value: SUCCESS if the ping succeeded, otherwise FAILURE
def pingFromClient(destIp, interface):
    return runClientCommand("ping -c 3 -I %s %s" % (interface, destIp))


# Function Name : isValidIPv4
# Syntax      : isValidIPv4(address)
# Description : Checks whether a string is a syntactically valid IPv4 address
# Parameters  : address - candidate address
# Return Value: True if valid, otherwise False
def isValidIPv4(address):
    try:
        ipaddress.IPv4Address(address.strip())
        return True
    except (ValueError, AttributeError):
        return False


# Function Name : getPrefixLength
# Syntax      : getPrefixLength(subnetMask)
# Description : Converts a dotted IPv4 subnet mask into a prefix length
# Parameters  : subnetMask - dotted IPv4 mask, e.g. 255.255.255.0
# Return Value: Prefix length as integer, or 0 if the mask is invalid
def getPrefixLength(subnetMask):
    try:
        return ipaddress.ip_network("0.0.0.0/%s" % subnetMask).prefixlen
    except ValueError:
        return 0


# Function Name : getHostInstanceByMac
# Syntax      : getHostInstanceByMac(tr181obj, macAddress)
# Description : Enumerates Device.Hosts.Host.{i} rows and finds the rows whose PhysAddress matches a MAC
# Parameters  : tr181obj - tdkbtr181 library object
#               macAddress - client MAC address
# Return Value: (hostIndex, matchCount); hostIndex is the last matching instance or "" if none
def getHostInstanceByMac(tr181obj, macAddress):
    hostIndex = ""
    matches = 0
    tdkTestObj = tr181obj.createTestStep("TDKB_TR181Stub_Get")
    actualresult, count = getTR181Value(tdkTestObj, "Device.Hosts.HostNumberOfEntries")
    if "SUCCESS" in actualresult and count.strip().isdigit():
        for index in range(1, int(count) + 1):
            tdkTestObj = tr181obj.createTestStep("TDKB_TR181Stub_Get")
            actualresult, mac = getTR181Value(tdkTestObj, "Device.Hosts.Host.%d.PhysAddress" % index)
            if "SUCCESS" in actualresult and mac.strip().upper() == macAddress.strip().upper():
                matches = matches + 1
                hostIndex = str(index)
    return hostIndex, matches


# Function Name : getHostFieldValue
# Syntax      : getHostFieldValue(tr181obj, hostIndex, fieldName)
# Description : Reads one field of a Device.Hosts.Host.{i} row
# Parameters  : tr181obj - tdkbtr181 library object
#               hostIndex - Host instance number
#               fieldName - field name, e.g. IPAddress, Active, LeaseTimeRemaining
# Return Value: Field value, or empty string if the read failed
def getHostFieldValue(tr181obj, hostIndex, fieldName):
    tdkTestObj = tr181obj.createTestStep("TDKB_TR181Stub_Get")
    actualresult, value = getTR181Value(tdkTestObj, "Device.Hosts.Host.%s.%s" % (hostIndex, fieldName))
    if "SUCCESS" in actualresult:
        return value.strip()
    return ""


# Function Name : waitForHostActive
# Syntax      : waitForHostActive(tr181obj, hostIndex, expectedState, timeoutSec)
# Description : Polls Device.Hosts.Host.{i}.Active every 30 seconds until it equals the expected state
# Parameters  : tr181obj - tdkbtr181 library object
#               hostIndex - Host instance number
#               expectedState - "true" or "false"
#               timeoutSec - maximum wait in seconds
# Return Value: True if the expected state was observed within the timeout, otherwise False
def waitForHostActive(tr181obj, hostIndex, expectedState, timeoutSec):
    elapsed = 0
    while True:
        if getHostFieldValue(tr181obj, hostIndex, "Active").lower() == expectedState:
            return True
        if elapsed >= timeoutSec:
            return False
        time.sleep(30)
        elapsed = elapsed + 30


# Function Name : getHostIPv4Entries
# Syntax      : getHostIPv4Entries(tr181obj, hostIndex)
# Description : Reads Device.Hosts.Host.{i}.IPv4AddressNumberOfEntries and every IPv4Address.{j}.IPAddress
# Parameters  : tr181obj - tdkbtr181 library object
#               hostIndex - Host instance number
# Return Value: (declaredCount, addressList); declaredCount is -1 if the count could not be read
def getHostIPv4Entries(tr181obj, hostIndex):
    tdkTestObj = tr181obj.createTestStep("TDKB_TR181Stub_Get")
    actualresult, count = getTR181Value(tdkTestObj, "Device.Hosts.Host.%s.IPv4AddressNumberOfEntries" % hostIndex)
    addresses = []
    if "SUCCESS" not in actualresult or not count.strip().isdigit():
        return -1, addresses
    for entry in range(1, int(count) + 1):
        tdkTestObj = tr181obj.createTestStep("TDKB_TR181Stub_Get")
        actualresult, value = getTR181Value(tdkTestObj, "Device.Hosts.Host.%s.IPv4Address.%d.IPAddress" % (hostIndex, entry))
        if "SUCCESS" in actualresult:
            addresses.append(value.strip())
    return int(count), addresses


# Function Name : getActiveHostCount
# Syntax      : getActiveHostCount(tr181obj)
# Description : Counts Device.Hosts.Host.{i} rows with Active=true
# Parameters  : tr181obj - tdkbtr181 library object
# Return Value: Number of active Host rows, or -1 if the table could not be read
def getActiveHostCount(tr181obj):
    tdkTestObj = tr181obj.createTestStep("TDKB_TR181Stub_Get")
    actualresult, count = getTR181Value(tdkTestObj, "Device.Hosts.HostNumberOfEntries")
    if "SUCCESS" not in actualresult or not count.strip().isdigit():
        return -1
    active = 0
    for index in range(1, int(count) + 1):
        if getHostFieldValue(tr181obj, index, "Active").lower() == "true":
            active = active + 1
    return active


# Function Name : getDhcpScope
# Syntax      : getDhcpScope(tr181obj)
# Description : Reads the DUT LAN gateway, subnet mask and DHCP pool range
# Parameters  : tr181obj - tdkbtr181 library object
# Return Value: (gateway, subnetMask, poolMin, poolMax); any value is empty if it could not be read
def getDhcpScope(tr181obj):
    values = []
    for paramName in ("Device.X_CISCO_COM_DeviceControl.LanManagementEntry.1.LanIPAddress",
                      "Device.X_CISCO_COM_DeviceControl.LanManagementEntry.1.LanSubnetMask",
                      "Device.DHCPv4.Server.Pool.1.MinAddress",
                      "Device.DHCPv4.Server.Pool.1.MaxAddress"):
        tdkTestObj = tr181obj.createTestStep("TDKB_TR181Stub_Get")
        actualresult, value = getTR181Value(tdkTestObj, paramName)
        if "SUCCESS" in actualresult:
            values.append(value.strip())
        else:
            values.append("")
    return values[0], values[1], values[2], values[3]


# Function Name : selectClientAddress
# Syntax      : selectClientAddress(gateway, subnetMask, poolMin, poolMax, scope, excludeList)
# Description : Selects a usable IPv4 address from the DUT LAN subnet; the gateway, broadcast and
#               excluded addresses are never selected
# Parameters  : gateway - DUT LAN IP
#               subnetMask - DUT LAN subnet mask
#               poolMin, poolMax - DHCP pool range
#               scope - "outside_pool" (inside the subnet, outside the pool),
#                       "inside_pool" (inside the pool) or
#                       "outside_subnet" (outside the subnet and the pool)
#               excludeList - list of addresses that must not be selected
# Return Value: Selected IPv4 address string, or empty string if none is available
def selectClientAddress(gateway, subnetMask, poolMin, poolMax, scope, excludeList):
    try:
        network = ipaddress.ip_network("%s/%s" % (gateway, subnetMask), strict=False)
        low = ipaddress.ip_address(poolMin)
        high = ipaddress.ip_address(poolMax)
        excluded = [ipaddress.ip_address(item) for item in excludeList if item]
        excluded.append(ipaddress.ip_address(gateway))
    except ValueError:
        return ""
    if scope == "outside_subnet":
        for octet in range(1, 255):
            candidate = ipaddress.ip_address("203.0.113.%d" % octet)
            if candidate not in network and not (low <= candidate <= high) and candidate not in excluded:
                return str(candidate)
        return ""
    for candidate in network.hosts():
        if candidate in excluded or candidate == network.broadcast_address:
            continue
        inPool = low <= candidate <= high
        if scope == "outside_pool" and not inPool:
            return str(candidate)
        if scope == "inside_pool" and inPool:
            return str(candidate)
    return ""
