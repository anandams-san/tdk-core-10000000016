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


# Function Name : isValidMACAddress
# Syntax      : isValidMACAddress(address)
# Description : Checks whether a string is a syntactically valid MAC address (xx:xx:xx:xx:xx:xx format)
# Parameters  : address - MAC address candidate string
# Return Value: True if valid, False otherwise
def isValidMACAddress(address):
    try:
        if not address or len(address) != 17:
            return False
        parts = address.split(':')
        if len(parts) != 6:
            return False
        for part in parts:
            int(part, 16)
        return True
    except (ValueError, AttributeError):
        return False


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


# Function Name : _runLanScript
# Syntax      : _runLanScript(event, *arguments)
# Description : Internal helper to execute a testbed script on the LAN interface
# Parameters  : event - script event name; *arguments - arguments to pass to script
# Return Value: Script output on success, or "FAILURE\n<error message>" on error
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


# Function Name : getLanConnectionProfile
# Syntax      : getLanConnectionProfile(interface)
# Description : Gets the active NetworkManager connection profile name for a LAN interface
# Parameters  : interface - LAN interface name (e.g., 'eth0')
# Return Value: Status code (0 for success) on first line, profile name on remaining lines
def getLanConnectionProfile(interface):
    return _runLanScript("get_connection_profile", interface)


# Function Name : getLanConnectionProfileDetails
# Syntax      : getLanConnectionProfileDetails(interface, setting)
# Description : Gets a specific setting from the active connection profile for a LAN interface
# Parameters  : interface - LAN interface name
#               setting - setting name (e.g., 'ipv4.addresses')
# Return Value: Status code on first line, setting value on remaining lines
def getLanConnectionProfileDetails(interface, setting):
    return _runLanScript(
        "get_connection_profile_setting", interface, setting)


# Function Name : getLanConnectionSettings
# Syntax      : getLanConnectionSettings(interface, settings)
# Description : Gets multiple settings from the active connection profile for a LAN interface
# Parameters  : interface - LAN interface name
#               settings - comma-separated setting names
# Return Value: Status code on first line, setting values on remaining lines
def getLanConnectionSettings(interface, settings):
    return _runLanScript(
        "get_connection_settings", interface, settings)


# Function Name : getLanDhcpOptions
# Syntax      : getLanDhcpOptions(interface)
# Description : Gets DHCP options from the LAN interface
# Parameters  : interface - LAN interface name
# Return Value: Status code on first line, DHCP options on remaining lines
def getLanDhcpOptions(interface):
    return _runLanScript("get_dhcp_options", interface)


# Function Name : modifyLanConnectionIPv4
# Syntax      : modifyLanConnectionIPv4(interface, ipAddress, prefixLength, gateway, neverDefault=None)
# Description : Modifies the LAN interface connection profile to use a static IPv4 address
# Parameters  : interface - LAN interface name
#               ipAddress - IPv4 to assign
#               prefixLength - subnet prefix
#               gateway - gateway IPv4
#               neverDefault - optional flag to prevent default route
# Return Value: Status code on first line; call activateLanConnection() to apply changes
def modifyLanConnectionIPv4(interface, ipAddress, prefixLength, gateway, neverDefault=None):
    return _runLanScript(
        "set_static_ipv4", interface, ipAddress, prefixLength, gateway,
        neverDefault or "")


# Function Name : activateLanConnection
# Syntax      : activateLanConnection(interface)
# Description : Activates the NetworkManager connection profile for a LAN interface
# Parameters  : interface - LAN interface name
# Return Value: Status code on first line (0 for success)
def activateLanConnection(interface):
    return _runLanScript("activate_connection", interface)


# Function Name : restoreLanConnectionDhcp
# Syntax      : restoreLanConnectionDhcp(interface, neverDefault=None)
# Description : Restores the LAN interface connection profile to use DHCP instead of static IP
# Parameters  : interface - LAN interface name
#               neverDefault - optional flag
# Return Value: Status code on first line; call activateLanConnection() to apply changes
def restoreLanConnectionDhcp(interface, neverDefault=None):
    return _runLanScript(
        "restore_dhcp_ipv4", interface, neverDefault or "")


# Function Name : pingFromClientAddress
# Syntax      : pingFromClientAddress(sourceAddress, destinationAddress)
# Description : Pings a destination from a specific LAN client source address
# Parameters  : sourceAddress - source IPv4
#               destinationAddress - destination IPv4
# Return Value: Status code on first line, ping output on remaining lines
def pingFromClientAddress(sourceAddress, destinationAddress):
    return _runLanScript(
        "ping_from_source_ip", sourceAddress, destinationAddress)


# Function Name : _runWlanScript
# Syntax      : _runWlanScript(event, *arguments)
# Description : Internal helper to execute a testbed script on the WLAN interface
# Parameters  : event - script event name
#               *arguments - arguments to pass to script
# Return Value: Script output on success, or "FAILURE\n<error message>" on error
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


# Function Name : getWlanConnectionProfile
# Syntax      : getWlanConnectionProfile(interface)
# Description : Gets the active NetworkManager connection profile name for a WLAN interface
# Parameters  : interface - WLAN interface name (e.g., 'wlan0')
# Return Value: Status code (0 for success) on first line, profile name on remaining lines
def getWlanConnectionProfile(interface):
    return _runWlanScript("get_connection_profile", interface)


# Function Name : getWlanConnectionProfileDetails
# Syntax      : getWlanConnectionProfileDetails(interface, setting)
# Description : Gets a specific setting from the active connection profile for a WLAN interface
# Parameters  : interface - WLAN interface name
#               setting - setting name (e.g., 'ipv4.addresses')
# Return Value: Status code on first line, setting value on remaining lines
def getWlanConnectionProfileDetails(interface, setting):
    return _runWlanScript(
        "get_connection_profile_setting", interface, setting)


# Function Name : getWlanConnectionSettings
# Syntax      : getWlanConnectionSettings(interface, settings)
# Description : Gets multiple settings from the active connection profile for a WLAN interface
# Parameters  : interface - WLAN interface name
#               settings - comma-separated setting names
# Return Value: Status code on first line, setting values on remaining lines
def getWlanConnectionSettings(interface, settings):
    return _runWlanScript(
        "get_connection_settings", interface, settings)


# Function Name : getWlanDhcpOptions
# Syntax      : getWlanDhcpOptions(interface)
# Description : Gets DHCP options from the WLAN interface
# Parameters  : interface - WLAN interface name
# Return Value: Status code on first line, DHCP options on remaining lines
def getWlanDhcpOptions(interface):
    return _runWlanScript("get_dhcp_options", interface)


# Function Name : modifyWlanConnectionIPv4
# Syntax      : modifyWlanConnectionIPv4(interface, ipAddress, prefixLength, gateway, neverDefault=None)
# Description : Modifies the WLAN interface connection profile to use a static IPv4 address
# Parameters  : interface - WLAN interface name
#               ipAddress - IPv4 to assign
#               prefixLength - subnet prefix
#               gateway - gateway IPv4
#               neverDefault - optional flag to prevent default route
# Return Value: Status code on first line; call activateWlanConnection() to apply changes
def modifyWlanConnectionIPv4(interface, ipAddress, prefixLength, gateway, neverDefault=None):
    return _runWlanScript(
        "set_static_ipv4", interface, ipAddress, prefixLength, gateway,
        neverDefault or "")


# Function Name : activateWlanConnection
# Syntax      : activateWlanConnection(interface)
# Description : Activates the NetworkManager connection profile for a WLAN interface
# Parameters  : interface - WLAN interface name
# Return Value: Status code on first line (0 for success)
def activateWlanConnection(interface):
    return _runWlanScript("activate_connection", interface)


# Function Name : restoreWlanConnectionDhcp
# Syntax      : restoreWlanConnectionDhcp(interface, neverDefault=None)
# Description : Restores the WLAN interface connection profile to use DHCP instead of static IP
# Parameters  : interface - WLAN interface name
#               neverDefault - optional flag
# Return Value: Status code on first line; call activateWlanConnection() to apply changes
def restoreWlanConnectionDhcp(interface, neverDefault=None):
    return _runWlanScript(
        "restore_dhcp_ipv4", interface, neverDefault or "")


# Function Name : pingWlanFromClientAddress
# Syntax      : pingWlanFromClientAddress(sourceAddress, destinationAddress)
# Description : Pings a destination from a specific WLAN client source address
# Parameters  : sourceAddress - source IPv4
#               destinationAddress - destination IPv4
# Return Value: Status code on first line, ping output on remaining lines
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
# Syntax      : waitForHostActive(tr181obj, hostIndex, expectedState, timeoutSec, pollSec=10)
# Description : Polls Device.Hosts.Host.{i}.Active every pollSec seconds until it equals the expected state
# Parameters  : tr181obj - tdkbtr181 library object; hostIndex - Host instance number
#               expectedState - "true" or "false"; timeoutSec - maximum wait in seconds
#               pollSec - polling interval in seconds (default 10)
# Return Value: True if the expected state was observed within the timeout, otherwise False
def waitForHostActive(tr181obj, hostIndex, expectedState, timeoutSec, pollSec=10):
    if not hostIndex:
        return False
    elapsed = 0
    while True:
        if getHostFieldValue(tr181obj, hostIndex, "Active").lower() == expectedState:
            return True
        if elapsed >= timeoutSec:
            return False
        time.sleep(pollSec)
        elapsed = elapsed + pollSec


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
# Description : Selects a usable IPv4 address from the DUT LAN subnet; gateway, broadcast and
#               excluded addresses are never selected
# Parameters  : gateway - DUT LAN IP
#               subnetMask - DUT LAN subnet mask
#               poolMin, poolMax - DHCP pool range
#               scope - "outside_pool", "inside_pool" or "outside_subnet"
#               excludeList - addresses to exclude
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


# Function Name : observeLeaseRenewal
# Syntax      : observeLeaseRenewal(tr181obj, hostIndex, stableWindowSec, totalTimeoutSec, pollIntervalSec=5)
# Description : Observes LeaseTimeRemaining and detects renewal by establishing a stable observation
#               window where lease times must decrease monotonically, then detecting an increase as renewal.
#               This avoids forcing renewal and works with any DHCP client.
# Parameters  : tr181obj - tdkbtr181 library object; hostIndex - Host instance number
#               stableWindowSec - minimum duration the lease must decrease before renewal can be detected
#               totalTimeoutSec - maximum total observation time before giving up
#               pollIntervalSec - polling interval in seconds (default 5)
# Return Value: True if lease renewal was detected within totalTimeoutSec, otherwise False
def observeLeaseRenewal(tr181obj, hostIndex, stableWindowSec, totalTimeoutSec, pollIntervalSec=5):
    if not hostIndex:
        return False

    totalElapsed = 0
    stableElapsed = 0
    lastLease = None

    while totalElapsed < totalTimeoutSec:
        currentLease = getHostFieldValue(tr181obj, hostIndex, "LeaseTimeRemaining")
        if not currentLease or not currentLease.isdigit():
            time.sleep(pollIntervalSec)
            totalElapsed = totalElapsed + pollIntervalSec
            continue

        currentLease = int(currentLease)

        if lastLease is None:
            lastLease = currentLease
            stableElapsed = 0
        elif currentLease < lastLease:
            stableElapsed = stableElapsed + pollIntervalSec
            lastLease = currentLease
        elif currentLease > lastLease:
            if stableElapsed >= stableWindowSec:
                return True
            stableElapsed = 0
            lastLease = currentLease
        else:
            stableElapsed = stableElapsed + pollIntervalSec

        time.sleep(pollIntervalSec)
        totalElapsed = totalElapsed + pollIntervalSec

    return False
