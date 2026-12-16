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

from time import sleep
import tdkbE2EUtility
from tdkbE2EUtility import executeCommand
from tdkutility import doSysutilExecuteCommand

# Function Name : computeThroughputRange
# Syntax      : computeThroughputRange(baseSpeedMbps, tolerancePercent, directions=1)
# Description : Computes the expected (lowerBound, upperBound) Mbit/s range
#               for a throughput check, given the nominal link speed, the
#               configured tolerance percentage, and how many simultaneous
#               directions are summed (1 for single-direction tests, 2 for
#               bidirectional tests).
# Parameters  : baseSpeedMbps - nominal forced link speed in Mbps (e.g. 10)
#               tolerancePercent - allowed tolerance below the nominal value,
#               as a percentage (e.g. 20 means allow down to 80% of nominal)
#               directions - number of directions summed (1 or 2)
# Return Value: tuple (lowerBound, upperBound) as floats
def computeThroughputRange(baseSpeedMbps, tolerancePercent, directions=1):
    upperBound = float(baseSpeedMbps) * directions
    lowerBound = upperBound * (1 - (float(tolerancePercent) / 100.0))
    return lowerBound, upperBound

# Function Name : startIperf3Server
# Syntax      : startIperf3Server(sysobj)
# Description : Unconditionally starts a daemonized iperf3 server on the DUT
#               (default port 5201)
# Parameters  : sysobj - sysutil TDKScriptingLibrary object
# Return Value: tuple (actualresult, details)
def startIperf3Server(sysobj):
    tdkTestObj = sysobj.createTestStep('ExecuteCmd')
    cmd = ("for fd in $(ls /proc/self/fd 2>/dev/null); do "
           "case $fd in 0|1|2) ;; *) eval \"exec $fd>&-\" 2>/dev/null ;; esac; "
           "done; iperf3 -s -D")
    actualresult, details = doSysutilExecuteCommand(tdkTestObj, cmd)
    return actualresult, details

# Function Name : stopIperf3Server
# Syntax      : stopIperf3Server(sysobj)
# Description : Stops the DUT's iperf3 server started by startIperf3Server.
#               Uses "pkill iperf3" (process-name match, not "-f" full
#               command line match) so the pkill invocation itself can never
#               match its own command line.
# Parameters  : sysobj - sysutil TDKScriptingLibrary object
# Return Value: tuple (actualresult, details)
def stopIperf3Server(sysobj):
    tdkTestObj = sysobj.createTestStep('ExecuteCmd')
    cmd = "pkill iperf3 2>/dev/null; echo SUCCESS"
    actualresult, details = doSysutilExecuteCommand(tdkTestObj, cmd)
    return actualresult, details

# Function Name : stopIperf3Client
# Syntax      : stopIperf3Client()
# Description : Defensive cleanup that stops any iperf3 client process left
#               running on the LAN client. Connects to the LAN client, runs
#               stop_iperf3_client, then disconnects.
# Parameters  : None
# Return Value: "SUCCESS"/"FAILURE"
def stopIperf3Client():
    connectStatus = tdkbE2EUtility.clientConnect("LAN")
    if "SUCCESS" not in connectStatus:
        return "FAILURE"
    command = "sudo sh %s stop_iperf3_client" % tdkbE2EUtility.lan_script
    status = executeCommand(command)
    tdkbE2EUtility.clientDisconnect()
    return status

# Function Name : getLanConnectionName
# Syntax      : getLanConnectionName(lanInterface)
# Description : Resolves the NetworkManager connection name bound to the
#               given LAN interface by invoking the get_lan_connection_name
#               shell function added to tdkbE2E_lan.sh.
# Parameters  : lanInterface - LAN client Ethernet interface (LAN_INTERFACE)
# Return Value: connection name string (for example "Wired connection 2"),
#               or empty string / error text when the lookup fails
def getLanConnectionName(lanInterface):
    command = "sudo sh %s get_lan_connection_name %s" % (tdkbE2EUtility.lan_script, lanInterface)
    status = executeCommand(command)
    return status

# Function Name : setLanLinkSpeedDuplex
# Syntax      : setLanLinkSpeedDuplex(connectionName, speed, duplex)
# Description : Forces or restores the link speed/duplex of the supplied
#               NetworkManager connection using the set_lan_link_speed_duplex
#               shell function (nmcli connection modify + nmcli connection up).
# Parameters  : connectionName - NetworkManager CONNECTION_NAME
#               speed - target speed in Mbps ("10"), or "0" to restore
#                       auto-negotiation
#               duplex - "half"/"full", or "" to restore auto-negotiation
# Return Value: "SUCCESS" when nmcli reports a successful activation,
#               otherwise "FAILURE"
def setLanLinkSpeedDuplex(connectionName, speed, duplex):
    command = "sudo sh %s set_lan_link_speed_duplex \"%s\" %s \"%s\"" % (
        tdkbE2EUtility.lan_script, connectionName, speed, duplex)
    status = executeCommand(command)
    return status

# Function Name : runIperf3LinkTest
# Syntax      : runIperf3LinkTest(gatewayIp, clientIp, reverse=False)
# Description : Runs a single-direction iperf3 throughput test via the
#               iperf3_link_test shell function and returns the parsed
#               receiver-line throughput in Mbit/s.
# Parameters  : gatewayIp - DUT LAN gateway IP (iperf3 server)
#               clientIp - LAN client bind IP
#               reverse - True for DUT-to-client (adds -R), False for
#                         client-to-DUT
# Return Value: receiver throughput in Mbit/s as a string, or "FAILURE"
def runIperf3LinkTest(gatewayIp, clientIp, reverse=False):
    # Traffic is forced out the LAN interface via "-B %s" below.
    direction = "R" if reverse else ""
    command = "sudo sh %s iperf3_link_test %s %s %s" % (
        tdkbE2EUtility.lan_script, gatewayIp, clientIp, direction)
    status = executeCommand(command)
    return status

# Function Name : runIperf3LinkTestBidir
# Syntax      : runIperf3LinkTestBidir(gatewayIp, clientIp)
# Description : Runs a --bidir iperf3 throughput test via the
#               iperf3_link_test_bidir shell function, which sums the two
#               receiver lines (TX-C + RX-C) and reports each direction.
# Parameters  : gatewayIp - DUT LAN gateway IP (iperf3 server)
#               clientIp - LAN client bind IP
# Return Value: tuple (sumMbps, direction1Mbps, direction2Mbps) as floats,
#               or (None, None, None) when parsing fails
def runIperf3LinkTestBidir(gatewayIp, clientIp):
    # Traffic is forced out the LAN interface via "-B %s" below.
    command = "sudo sh %s iperf3_link_test_bidir %s %s" % (
        tdkbE2EUtility.lan_script, gatewayIp, clientIp)
    status = executeCommand(command)
    try:
        parts = status.split(",")
        sumMbps = float(parts[0])
        dir1Mbps = float(parts[1])
        dir2Mbps = float(parts[2])
        return sumMbps, dir1Mbps, dir2Mbps
    except (ValueError, IndexError, AttributeError):
        return None, None, None

# Function Name : isReceiverValueInRange
# Syntax      : isReceiverValueInRange(value, lowerBound, upperBound)
# Description : Checks whether a parsed iperf3 receiver-line Mbit/s value
#               falls within the expected throughput range from the test
#               manifest's limits table.
# Parameters  : value - receiver throughput value (string or float)
#               lowerBound - minimum expected Mbit/s (inclusive)
#               upperBound - maximum expected Mbit/s (inclusive)
# Return Value: True when the value is numeric and within range, else False
def isReceiverValueInRange(value, lowerBound, upperBound):
    try:
        numericValue = float(value)
        return lowerBound <= numericValue <= upperBound
    except (ValueError, TypeError):
        return False
