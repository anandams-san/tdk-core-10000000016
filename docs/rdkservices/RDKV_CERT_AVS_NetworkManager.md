## TestScript Name
RDKV_CERT_AVS_NetworkManager

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [NetworkManager_Get_Device_Interfaces](#networkmanager_get_device_interfaces)
   - [NetworkManager_Get_Primary_Interface](#networkmanager_get_primary_interface)
   - [NetworkManager_Validate_Public_IPv4_IP](#networkmanager_validate_public_ipv4_ip)
   - [NetworkManager_Ping_IPv4_Endpoint](#networkmanager_ping_ipv4_endpoint)
   - [NetworkManager_Trace_IPv4_Endpoint](#networkmanager_trace_ipv4_endpoint)
   - [NetworkManager_Internet_IPv4_Connectivity](#networkmanager_internet_ipv4_connectivity)
   - [NetworkManager_GetAvailableInterfaces_With_Interface_Toggle](#networkmanager_getavailableinterfaces_with_interface_toggle)
   - [NetworkManager_On_Interface_StateChange_Event](#networkmanager_on_interface_statechange_event)
   - [NetworkManager_Wifi_Start_Stop_Scan](#networkmanager_wifi_start_stop_scan)
   - [NetworkManager_On_AvailableSSIDs_Event](#networkmanager_on_availablessids_event)
   - [NetworkManager_Get_Interface_State](#networkmanager_get_interface_state)
   - [NetworkManager_SetandGet_Interface_State](#networkmanager_setandget_interface_state)
   - [NetworkManager_Wifi_Connect_Disconnect](#networkmanager_wifi_connect_disconnect)
   - [NetworkManager_Get_Connected_SSID](#networkmanager_get_connected_ssid)
   - [NetworkManager_Get_Supported_Security_Modes](#networkmanager_get_supported_security_modes)
   - [NetworkManager_On_WifiStateChange_Event](#networkmanager_on_wifistatechange_event)
   - [NetworkManager_WifiConnect_With_Invalid_SSID_Passphrase](#networkmanager_wificonnect_with_invalid_ssid_passphrase)
   - [NetworkManager_On_AvailableSSIDs_Event_Not_Triggered](#networkmanager_on_availablessids_event_not_triggered)
   - [NetworkManager_SetandGet_Stun_Endpoint](#networkmanager_setandget_stun_endpoint)
   - [NetworkManager_5GHz_Wifi_Connect_Disconnect](#networkmanager_5ghz_wifi_connect_disconnect)
   - [NetworkManager_5GHz_Get_Connected_SSID](#networkmanager_5ghz_get_connected_ssid)
   - [NetworkManager_SetInterfaceState_Without_Enable_Parameter](#networkmanager_setinterfacestate_without_enable_parameter)
   - [NetworkManager_SetInterfaceState_Without_Parameter](#networkmanager_setinterfacestate_without_parameter)
   - [NetworkManager_GetInterfaceState_With_Invalid_Parameter](#networkmanager_getinterfacestate_with_invalid_parameter)
   - [NetworkManager_Logging_Level](#networkmanager_logging_level)
   - [NetworkManager_Set_Lowest_Logging_Level](#networkmanager_set_lowest_logging_level)
   - [NetworkManager_Set_Mid-range_Logging_Level](#networkmanager_set_mid-range_logging_level)
   - [NetworkManager_Set_Highest_Logging_Level](#networkmanager_set_highest_logging_level)
   - [NetworkManager_Get_Wifi_State](#networkmanager_get_wifi_state)
   - [NetworkManager_Connect_Wifi_And_Get_Wifi_State](#networkmanager_connect_wifi_and_get_wifi_state)
   - [NetworkManager_Set_Single_Connectivity_Test_Endpoints](#networkmanager_set_single_connectivity_test_endpoints)
   - [NetworkManager_Set_Five_Connectivity_Test_Endpoints](#networkmanager_set_five_connectivity_test_endpoints)
   - [NetworkManager_Get_Wifi_State_After_Connecting_To_Wifi](#networkmanager_get_wifi_state_after_connecting_to_wifi)
   - [NetworkManager_Start_Scan_And_Get_Wifi_State](#networkmanager_start_scan_and_get_wifi_state)
   - [NetworkManager_Get_Wifi_State_On_Connecting_To_Invalid_Wifi_SSID](#networkmanager_get_wifi_state_on_connecting_to_invalid_wifi_ssid)
   - [NetworkManager_SetandGet_Connectivity_Test_Endpoints](#networkmanager_setandget_connectivity_test_endpoints)
   - [NetworkManager_WiFi_StateChange_Event_On_Connecting_To_Wifi](#networkmanager_wifi_statechange_event_on_connecting_to_wifi)
   - [NetworkManager_Set_Invalid_Interface_State](#networkmanager_set_invalid_interface_state)
   - [NetworkManager_GetInterfaceState_With_Empty_Parameter](#networkmanager_getinterfacestate_with_empty_parameter)
   - [NetworkManager_Ping_Invalid_Endpoint](#networkmanager_ping_invalid_endpoint)
   - [NetworkManager_Ping_Endpoint_With_Invalid_IPVersion](#networkmanager_ping_endpoint_with_invalid_ipversion)
   - [NetworkManager_Remove_Invalid_SSID](#networkmanager_remove_invalid_ssid)
   - [NetworkManager_Remove_Empty_SSID](#networkmanager_remove_empty_ssid)
   - [NetworkManager_GetInterfaceState_Without_Parameter](#networkmanager_getinterfacestate_without_parameter)
   - [NetworkManager_Get_Known_SSID](#networkmanager_get_known_ssid)
   - [NetworkManager_GetIPSettings_With_Invalid_Parameter](#networkmanager_getipsettings_with_invalid_parameter)
   - [NetworkManager_SetInterfaceState_Without_Interface_Parameter](#networkmanager_setinterfacestate_without_interface_parameter)
   - [NetworkManager_SetInterfaceState_With_Invalid_Parameters](#networkmanager_setinterfacestate_with_invalid_parameters)
   - [NetworkManager_Add_and_Remove_SSID](#networkmanager_add_and_remove_ssid)
   - [NetworkManager_SetStunEndpoint_With_Invalid_Endpoint](#networkmanager_setstunendpoint_with_invalid_endpoint)
   - [NetworkManager_SetStunEndpoint_With_Invalid_Port](#networkmanager_setstunendpoint_with_invalid_port)
   - [NetworkManager_SetStunEndpoint_Without_Endpoint](#networkmanager_setstunendpoint_without_endpoint)
   - [NetworkManager_SetStunEndpoint_Without_Port](#networkmanager_setstunendpoint_without_port)
   - [NetworkManager_SetStunEndpoint_Without_Parameters](#networkmanager_setstunendpoint_without_parameters)
   - [NetworkManager_AddToKnownSSIDs_With_Empty_SSID](#networkmanager_addtoknownssids_with_empty_ssid)
   - [NetworkManager_AddToKnownSSIDs_With_Empty_Passphrase](#networkmanager_addtoknownssids_with_empty_passphrase)
   - [NetworkManager_AddToKnownSSIDs_With_Empty_SSID_Passphrase](#networkmanager_addtoknownssids_with_empty_ssid_passphrase)
   - [NetworkManager_AddToKnownSSIDs_Without_Parameters](#networkmanager_addtoknownssids_without_parameters)
   - [NetworkManager_SetIPSettings_With_Empty_Interface](#networkmanager_setipsettings_with_empty_interface)
   - [NetworkManager_SetIPSettings_With_Invalid_Interface](#networkmanager_setipsettings_with_invalid_interface)
   - [NetworkManager_SetIPSettings_With_Empty_Ipversion](#networkmanager_setipsettings_with_empty_ipversion)
   - [NetworkManager_SetIPSettings_With_Invalid_Ipversion](#networkmanager_setipsettings_with_invalid_ipversion)
   - [NetworkManager_SetIPSettings_With_Invalid_Ipaddress](#networkmanager_setipsettings_with_invalid_ipaddress)
   - [NetworkManager_SetIPSettings_With_Invalid_Gateway](#networkmanager_setipsettings_with_invalid_gateway)
   - [NetworkManager_SetIPSettings_With_Invalid_PrimaryDNS](#networkmanager_setipsettings_with_invalid_primarydns)
   - [NetworkManager_SetIPSettings_With_Invalid_SecondaryDNS](#networkmanager_setipsettings_with_invalid_secondarydns)
   - [NetworkManager_SSID_Frequency_Checker_2.4GHz](#networkmanager_ssid_frequency_checker_2.4ghz)
   - [NetworkManager_SSID_Frequency_Checker_5GHz](#networkmanager_ssid_frequency_checker_5ghz)
   - [NetworkManager_Scan_Specific_SSID_2.4GHz](#networkmanager_scan_specific_ssid_2.4ghz)
   - [NetworkManager_Scan_Specific_SSID_5GHz](#networkmanager_scan_specific_ssid_5ghz)
   - [NetworkManager_Trace_Empty_Endpoint](#networkmanager_trace_empty_endpoint)
   - [NetworkManager_Trace_Without_Parameter](#networkmanager_trace_without_parameter)
   - [NetworkManager_Wifi_Connect_Without_Parameter](#networkmanager_wifi_connect_without_parameter)
   - [NetworkManager_Get_Public_IPv6_IP](#networkmanager_get_public_ipv6_ip)
   - [NetworkManager_Internet_IPv6_Connectivity](#networkmanager_internet_ipv6_connectivity)
   - [NetworkManager_Get_IPSettings_IPv6](#networkmanager_get_ipsettings_ipv6)
   - [NetworkManager_Primary_Interface_After_LightSleep](#networkmanager_primary_interface_after_lightsleep)
   - [NetworkManager_Connect_To_Known_SSID_2.4GHz](#networkmanager_connect_to_known_ssid_2-4ghz)
   - [NetworkManager_Connect_To_Known_SSID_5GHz](#networkmanager_connect_to_known_ssid_5ghz)
   - [NetworkManager_Set_Host_Name](#networkmanager_set_host_name)
   - [NetworkManager_ActivateDeactivate_Event_Test](#networkmanager_activatedeactivate_event_test)
   - [NetworkManager_Wifi_Connect_Error](#networkmanager_wifi_connect_error)
   - [NetworkManager_GetAvailableInterfaces_Error](#networkmanager_getavailableinterfaces_error)
   - [NetworkManager_GetPrimaryInterface_Error](#networkmanager_getprimaryinterface_error)
   - [NetworkManager_GetPublicIP_Error](#networkmanager_getpublicip_error)
   - [NetworkManager_Ping_Error](#networkmanager_ping_error)
   - [NetworkManager_Trace_Error](#networkmanager_trace_error)
   - [NetworkManager_IsConnectedToInternet_Error](#networkmanager_isconnectedtointernet_error)
   - [NetworkManager_GetInterfaceState_Error](#networkmanager_getinterfacestate_error)
   - [NetworkManager_SetInterfaceState_Error](#networkmanager_setinterfacestate_error)
   - [NetworkManager_StopWiFiScan_Error](#networkmanager_stopwifiscan_error)
   - [NetworkManager_WiFiDisconnect_Error](#networkmanager_wifidisconnect_error)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **NetworkManager** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.NetworkManager` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_NetworkManager_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 2: Register_And_Listen_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Subscribe to the onInterfaceStateChange event | Register a WebSocket event listener for `onInterfaceStateChange` to receive `onInterfaceStateChange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.register", "params": {"event": "onInterfaceStateChange", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 2 | Subscribe to the onAvailableSSIDs event | Register a WebSocket event listener for `onAvailableSSIDs` to receive `onAvailableSSIDs` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.register", "params": {"event": "onAvailableSSIDs", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 3 | Subscribe to the onWiFiStateChange event | Register a WebSocket event listener for `onWiFiStateChange` to receive `onWiFiStateChange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.register", "params": {"event": "onWiFiStateChange", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 4 | Subscribe to the statechange event | Register a WebSocket event listener for `statechange` to receive `statechange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.register", "params": {"event": "statechange", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |

### Plugin Pre-condition 3: Configure_Device_Parameter

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Configure custom timeout for ping and trace | `CUSTOM_TIMEOUT_FOR_PING_AND_TRACE` must be set to the custom timeout to ping or trace the particular endpoint | The `CUSTOM_TIMEOUT_FOR_PING_AND_TRACE` value should be correctly configured in the device-specific config file |
| 2 | Configure connectivity test endpoints | `CONNECTIVITY_TEST_ENDPOINTS` must be configured with a maximum of 5 endpoints | The `CONNECTIVITY_TEST_ENDPOINTS` value should be correctly configured in the device-specific config file |
| 3 | Configure wifi security mode | `WIFI_SECURITY_MODE` must be set to the security mode used for 2.4GHZ connecting | The `WIFI_SECURITY_MODE` value should be correctly configured in the device-specific config file |
| 4 | Configure wifi security mode 5ghz | `WIFI_SECURITY_MODE_5GHZ` must be set to the security mode used for 5GHZ connecting | The `WIFI_SECURITY_MODE_5GHZ` value should be correctly configured in the device-specific config file |
| 5 | Configure wifi invalid passphrase | `WIFI_INVALID_PASSPHRASE` must be set to the invalid passphrase for negative test case | The `WIFI_INVALID_PASSPHRASE` value should be correctly configured in the device-specific config file |
| 6 | Configure wifi invalid SSID name | `WIFI_INVALID_SSID_NAME` must be set to the invalid SSID name for negative test case | The `WIFI_INVALID_SSID_NAME` value should be correctly configured in the device-specific config file |
| 7 | Configure enable disable interfacename | `NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME` must be set to the name of the interface to enable or disable Example : eth0 or wlan0 | The `NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME` value should be correctly configured in the device-specific config file |
| 8 | Configure interface details | `NETWORKMANAGER_INTERFACE_DETAILS` must be set to the name of the current interface Example : eth0 or wlan0 | The `NETWORKMANAGER_INTERFACE_DETAILS` value should be correctly configured in the device-specific config file |
| 9 | Configure ethernet cableconnected status | `NETWORKMANAGER_ETHERNET_CABLECONNECTED_STATUS` must be set to 'yes' if the device is connected to an ethernet cable, otherwise 'no' | The `NETWORKMANAGER_ETHERNET_CABLECONNECTED_STATUS` value should be correctly configured in the device-specific config file |
| 10 | Configure ipv6 support | `NETWORKMANAGER_IPV6_SUPPORT` must be set to 'yes' if IPv6 support is available in the environment otherwise set to 'no' | The `NETWORKMANAGER_IPV6_SUPPORT` value should be correctly configured in the device-specific config file |
| 11 | Configure max connectivity test endpoints | `NETWORKMANAGER_MAX_CONNECTIVITY_TEST_ENDPOINTS` must be set to the endpoints value required for the test | The `NETWORKMANAGER_MAX_CONNECTIVITY_TEST_ENDPOINTS` value should be correctly configured in the device-specific config file |
| 12 | Configure invalid endpoint | `NETWORKMANAGER_INVALID_ENDPOINT` must be set to the endpoint value required for the test | The `NETWORKMANAGER_INVALID_ENDPOINT` value should be correctly configured in the device-specific config file |
| 13 | Configure invalid port | `NETWORKMANAGER_INVALID_PORT` must be set to the port value required for the test | The `NETWORKMANAGER_INVALID_PORT` value should be correctly configured in the device-specific config file |
| 14 | Configure test ipaddress | `NETWORKMANAGER_TEST_IPADDRESS` must be set to the endpoint value required for the test | The `NETWORKMANAGER_TEST_IPADDRESS` value should be correctly configured in the device-specific config file |
| 15 | Configure test port | `NETWORKMANAGER_TEST_PORT` must be set to the port value required for the test | The `NETWORKMANAGER_TEST_PORT` value should be correctly configured in the device-specific config file |
| 16 | Configure test interface | `NETWORKMANAGER_TEST_INTERFACE` must be set to the interface value required for the test | The `NETWORKMANAGER_TEST_INTERFACE` value should be correctly configured in the device-specific config file |
| 17 | Configure test ipversion | `NETWORKMANAGER_TEST_IPVERSION` must be set to the IP version value required for the test | The `NETWORKMANAGER_TEST_IPVERSION` value should be correctly configured in the device-specific config file |
| 18 | Configure test autoconfig | `NETWORKMANAGER_TEST_AUTOCONFIG` must be set to the auto-configuration value required for the test | The `NETWORKMANAGER_TEST_AUTOCONFIG` value should be correctly configured in the device-specific config file |
| 19 | Configure test prefix | `NETWORKMANAGER_TEST_PREFIX` must be set to the prefix value required for the test | The `NETWORKMANAGER_TEST_PREFIX` value should be correctly configured in the device-specific config file |
| 20 | Configure test gateway | `NETWORKMANAGER_TEST_GATEWAY` must be set to the gateway value required for the test | The `NETWORKMANAGER_TEST_GATEWAY` value should be correctly configured in the device-specific config file |
| 21 | Configure test primary DNS | `NETWORKMANAGER_TEST_PRIMARY_DNS` must be set to the primary DNS value required for the test | The `NETWORKMANAGER_TEST_PRIMARY_DNS` value should be correctly configured in the device-specific config file |
| 22 | Configure test secondary DNS | `NETWORKMANAGER_TEST_SECONDARY_DNS` must be set to the secondary DNS value required for the test | The `NETWORKMANAGER_TEST_SECONDARY_DNS` value should be correctly configured in the device-specific config file |
| 23 | Configure ping IP | `PING_IP` must be set to the IP address which is accessible from Device under test | The `PING_IP` value should be correctly configured in the device-specific config file |
| 24 | Configure trace IP | `TRACE_IP` must be set to the endpoint value required for the test | The `TRACE_IP` value should be correctly configured in the device-specific config file |
| 25 | Configure wifi SSID name | `WIFI_SSID_NAME` must be set to the wifi 2.4GHZ SSID of the End Point | The `WIFI_SSID_NAME` value should be correctly configured in the device-specific config file |
| 26 | Configure wifi passphrase | `WIFI_PASSPHRASE` must be set to the passphrase of the 2.4GHZ SSID | The `WIFI_PASSPHRASE` value should be correctly configured in the device-specific config file |
| 27 | Configure wifi SSID name 5ghz | `WIFI_SSID_NAME_5GHZ` must be set to the wifi 5GHZ SSID of the End Point | The `WIFI_SSID_NAME_5GHZ` value should be correctly configured in the device-specific config file |
| 28 | Configure wifi passphrase 5ghz | `WIFI_PASSPHRASE_5GHZ` must be set to the passphrase of the 5GHZ SSID | The `WIFI_PASSPHRASE_5GHZ` value should be correctly configured in the device-specific config file |
## Test Cases

<a id="networkmanager_get_device_interfaces"></a>
### TestCase Name
NetworkManager_Get_Device_Interfaces

### TestCase ID
NM_01

### TestCase Objective
Gets list of interfaces supported by device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get device interfaces | Invoke GetAvailableInterfaces on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetAvailableInterfaces"}' http://127.0.0.1:9998/jsonrpc` | Verify that the available interfaces are returned successfully |

---

<a id="networkmanager_get_primary_interface"></a>
### TestCase Name
NetworkManager_Get_Primary_Interface

### TestCase ID
NM_02

### TestCase Objective
Gets primary/default interface of the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get device interfaces | Invoke GetAvailableInterfaces on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetAvailableInterfaces"}' http://127.0.0.1:9998/jsonrpc` | Verify that the available interfaces are returned successfully |
| 2 | Get Primary/Default interface | Invoke GetPrimaryInterface on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetPrimaryInterface"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` returned `interface` is one of the values retrieved in step 1  |

---

<a id="networkmanager_validate_public_ipv4_ip"></a>
### TestCase Name
NetworkManager_Validate_Public_IPv4_IP

### TestCase ID
NM_03

### TestCase Objective
Validate public IPv4 IP address of the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get public IP address | Execute command on the device curl -s ifconfig.me | Verify that the public IP address is returned successfully |
| 2 | Get public IPv4 IP | Invoke GetPublicIP on org.rdk.NetworkManager with ipversion: "IPv4"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetPublicIP", "params": {"ipversion": "IPv4"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` public ip matches value from step 1  |

---

<a id="networkmanager_ping_ipv4_endpoint"></a>
### TestCase Name
NetworkManager_Ping_IPv4_Endpoint

### TestCase ID
NM_04

### TestCase Objective
Pings the specified end point

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Ping specified network endpoint | Invoke Ping on org.rdk.NetworkManager with endpoint: "<PING_IP>", ipversion: "IPv4", count: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.Ping", "params": {"endpoint": "<PING_IP>", "ipversion": "IPv4", "count": 10}}' http://127.0.0.1:9998/jsonrpc` | Verify that the ping to `<PING_IP>` succeeds with `10` packets as expected  |

---

<a id="networkmanager_trace_ipv4_endpoint"></a>
### TestCase Name
NetworkManager_Trace_IPv4_Endpoint

### TestCase ID
NM_05

### TestCase Objective
Traces the specified end point

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Trace route to specified network endpoint | Invoke Trace on org.rdk.NetworkManager with endpoint: "<TRACE_IP>", ipversion: "IPv4", packets: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.Trace", "params": {"endpoint": "<TRACE_IP>", "ipversion": "IPv4", "packets": 10}}' http://127.0.0.1:9998/jsonrpc` | Verify that the trace route to `<TRACE_IP>` completes successfully as expected  |

---

<a id="networkmanager_internet_ipv4_connectivity"></a>
### TestCase Name
NetworkManager_Internet_IPv4_Connectivity

### TestCase ID
NM_06

### TestCase Objective
Seeks whether the device has internet connectivity

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Internet IPv4 connectivity | Invoke IsConnectedToInternet on org.rdk.NetworkManager with ipversion: "IPv4"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.IsConnectedToInternet", "params": {"ipversion": "IPv4"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API returns `true` as the expected result  |

---

<a id="networkmanager_getavailableinterfaces_with_interface_toggle"></a>
### TestCase Name
NetworkManager_GetAvailableInterfaces_With_Interface_Toggle

### TestCase ID
NM_07

### TestCase Objective
Verify that the GetAvailableInterfaces method returns the correct list of available interfaces when interface is enabled or disabled

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Invoke GetInterfaceState on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | Invoke SetInterfaceState on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>", enabled: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>", "enabled": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | Invoke GetInterfaceState on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state matches toggled value from step 1  |
| 4 | Get device interfaces | Invoke GetAvailableInterfaces on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetAvailableInterfaces"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state matches toggled value from step 1  |

---

<a id="networkmanager_on_interface_statechange_event"></a>
### TestCase Name
NetworkManager_On_Interface_StateChange_Event

### TestCase ID
NM_08

### TestCase Objective
Check if the event is triggered upon a change in the interface state

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Invoke GetInterfaceState on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | Invoke SetInterfaceState on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>", enabled: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>", "enabled": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Check on interface StateChange event | Listen for Event_On_Interface_StateChange event (wait 5s) | Ensure the `onInterfaceStateChange` event is received and the interface state change is validated |
| 4 | Get interface state | Invoke GetInterfaceState on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state matches toggled value from step 1  |

---

<a id="networkmanager_wifi_start_stop_scan"></a>
### TestCase Name
NetworkManager_Wifi_Start_Stop_Scan

### TestCase ID
NM_09

### TestCase Objective
Check if the start and stop wifi scan methods can successfully initiate and stop the wifi scanning process

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |

---

<a id="networkmanager_on_availablessids_event"></a>
### TestCase Name
NetworkManager_On_AvailableSSIDs_Event

### TestCase ID
NM_10

### TestCase Objective
Check if the event is triggered when initiating a wifi scan

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received and the SSID list is validated |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |

---

<a id="networkmanager_get_interface_state"></a>
### TestCase Name
NetworkManager_Get_Interface_State

### TestCase ID
NM_11

### TestCase Objective
Ensure that the GetInterfaceState method successfully returns the state when provided with a valid network interface

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Invoke GetInterfaceState on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_INTERFACE_DETAILS>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "<NETWORKMANAGER_INTERFACE_DETAILS>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |

---

<a id="networkmanager_setandget_interface_state"></a>
### TestCase Name
NetworkManager_SetandGet_Interface_State

### TestCase ID
NM_12

### TestCase Objective
Check GetInterfaceState method returns the correct interface state after using the SetInterfaceState method

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Invoke GetInterfaceState on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | Invoke SetInterfaceState on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>", enabled: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>", "enabled": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | Invoke GetInterfaceState on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "<NETWORKMANAGER_ENABLE_DISABLE_INTERFACENAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state matches toggled value from step 1  |

---

<a id="networkmanager_wifi_connect_disconnect"></a>
### TestCase Name
NetworkManager_Wifi_Connect_Disconnect

### TestCase ID
NM_13

### TestCase Objective
Check if the connect and disconnect wifi methods can successfully establish and terminate the wifi connection

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received and the SSID list is validated |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |
| 4 | Connect to WiFi network | Invoke WiFiConnect on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME>", passphrase: "<WIFI_PASSPHRASE>", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiConnect", "params": {"ssid": "<WIFI_SSID_NAME>", "passphrase": "<WIFI_PASSPHRASE>", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi connected successfully  |
| 5 | Disconnect from WiFi network | Invoke WiFiDisconnect on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

---

<a id="networkmanager_get_connected_ssid"></a>
### TestCase Name
NetworkManager_Get_Connected_SSID

### TestCase ID
NM_14

### TestCase Objective
Ensure that the GetConnectedSSID method successfully returns the correct SSID information when all parameters are valid

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received and the SSID list is validated |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |
| 4 | Connect to WiFi network | Invoke WiFiConnect on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME>", passphrase: "<WIFI_PASSPHRASE>", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiConnect", "params": {"ssid": "<WIFI_SSID_NAME>", "passphrase": "<WIFI_PASSPHRASE>", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi connected successfully  |
| 5 | Check get connected SSID | Invoke GetConnectedSSID on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetConnectedSSID"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` connected SSID returned  |
| 6 | Disconnect from WiFi network | Invoke WiFiDisconnect on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

---

<a id="networkmanager_get_supported_security_modes"></a>
### TestCase Name
NetworkManager_Get_Supported_Security_Modes

### TestCase ID
NM_15

### TestCase Objective
Returns the Wifi security modes that the device supports

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get supported security modes | Invoke GetSupportedSecurityModes on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetSupportedSecurityModes"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` non-empty list of supported WiFi security modes returned  |

---

<a id="networkmanager_on_wifistatechange_event"></a>
### TestCase Name
NetworkManager_On_WifiStateChange_Event

### TestCase ID
NM_16

### TestCase Objective
Check whether the wifistatechange event is triggered upon connecting to and disconnecting from wifi

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received and the SSID list is validated |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |
| 4 | Connect to WiFi network | Invoke WiFiConnect on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME>", passphrase: "<WIFI_PASSPHRASE>", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiConnect", "params": {"ssid": "<WIFI_SSID_NAME>", "passphrase": "<WIFI_PASSPHRASE>", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi connected successfully  |
| 5 | Check on WiFiStateChange event | Listen for Event_On_WiFiStateChange event (wait 10s) | Verify that `success` : `true` `state`: `5`, `status`: `WIFI_STATE_CONNECTED`  |
| 6 | Check get connected SSID | Invoke GetConnectedSSID on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetConnectedSSID"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` connected SSID returned  |
| 7 | Disconnect from WiFi network | Invoke WiFiDisconnect on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |
| 8 | Check on WiFiStateChange event | Listen for Event_On_WiFiStateChange event (wait 10s) | Verify that `success` : `true` `state`: `2`, `status`: `WIFI_STATE_DISCONNECTED`  |

---

<a id="networkmanager_wificonnect_with_invalid_ssid_passphrase"></a>
### TestCase Name
NetworkManager_WifiConnect_With_Invalid_SSID_Passphrase

### TestCase ID
NM_17

### TestCase Objective
Check if the wifi connect method fails when provided with an invalid SSID and passphrase

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Connect to WiFi network | Invoke WiFiConnect on org.rdk.NetworkManager with ssid: "<WIFI_INVALID_SSID_NAME>", passphrase: "<WIFI_INVALID_PASSPHRASE>", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiConnect", "params": {"ssid": "<WIFI_INVALID_SSID_NAME>", "passphrase": "<WIFI_INVALID_PASSPHRASE>", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_on_availablessids_event_not_triggered"></a>
### TestCase Name
NetworkManager_On_AvailableSSIDs_Event_Not_Triggered

### TestCase ID
NM_18

### TestCase Objective
Check if the onAvailableSSID event is triggered after stopping the wifi scan

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received and the SSID list is validated |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |
| 4 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Verify that the event is received and validated |

---

<a id="networkmanager_setandget_stun_endpoint"></a>
### TestCase Name
NetworkManager_SetandGet_Stun_Endpoint

### TestCase ID
NM_19

### TestCase Objective
Check GetStunEndpoint method returns the correct endpoint after using the SetStunEndpoint method

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get stun endpoint | Invoke GetStunEndpoint on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetStunEndpoint"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `endpoint` and `port` returned  |
| 2 | Set stun endpoint | Invoke SetStunEndpoint on org.rdk.NetworkManager with endpoint: "<result_step_1>", port: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetStunEndpoint", "params": {"endpoint": "<result_step_1>", "port": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Stun Endpoint set successfully  |
| 3 | Get stun endpoint | Invoke GetStunEndpoint on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetStunEndpoint"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `endpoint` and `port` match values from step 1  |

---

<a id="networkmanager_5ghz_wifi_connect_disconnect"></a>
### TestCase Name
NetworkManager_5GHz_Wifi_Connect_Disconnect

### TestCase ID
NM_20

### TestCase Objective
Check if the connect and disconnect wifi methods can successfully establish and terminate the 5GHz wifi connection

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received and the SSID list is validated |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |
| 4 | Connect to WiFi network | Invoke WiFiConnect on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME_5GHZ>", passphrase: "<WIFI_PASSPHRASE_5GHZ>", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiConnect", "params": {"ssid": "<WIFI_SSID_NAME_5GHZ>", "passphrase": "<WIFI_PASSPHRASE_5GHZ>", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi connected successfully  |
| 5 | Disconnect from WiFi network | Invoke WiFiDisconnect on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

---

<a id="networkmanager_5ghz_get_connected_ssid"></a>
### TestCase Name
NetworkManager_5GHz_Get_Connected_SSID

### TestCase ID
NM_21

### TestCase Objective
Ensure that the GetConnectedSSID method successfully returns the correct 5Ghz SSID information when all parameters are valid

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received and the SSID list is validated |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |
| 4 | Connect to WiFi network | Invoke WiFiConnect on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME_5GHZ>", passphrase: "<WIFI_PASSPHRASE_5GHZ>", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiConnect", "params": {"ssid": "<WIFI_SSID_NAME_5GHZ>", "passphrase": "<WIFI_PASSPHRASE_5GHZ>", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi connected successfully  |
| 5 | Check get connected SSID | Invoke GetConnectedSSID on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetConnectedSSID"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` connected SSID returned  |
| 6 | Disconnect from WiFi network | Invoke WiFiDisconnect on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

---

<a id="networkmanager_setinterfacestate_without_enable_parameter"></a>
### TestCase Name
NetworkManager_SetInterfaceState_Without_Enable_Parameter

### TestCase ID
NM_22

### TestCase Objective
Check if the SetInterfaceState method returns an error when enabled parameter is not provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetInterfaceState without enable parameter | Invoke SetInterfaceState on org.rdk.NetworkManager with interface: "eth0"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "eth0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_setinterfacestate_without_parameter"></a>
### TestCase Name
NetworkManager_SetInterfaceState_Without_Parameter

### TestCase ID
NM_23

### TestCase Objective
Check if the SetInterfaceState method returns an error when parameter is not provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetInterfaceState without parameter | Invoke SetInterfaceState on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_getinterfacestate_with_invalid_parameter"></a>
### TestCase Name
NetworkManager_GetInterfaceState_With_Invalid_Parameter

### TestCase ID
NM_24

### TestCase Objective
Check if the GetInterfaceState method returns an error when invalid parameter is provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | GetInterfaceState with invalid parameter | Invoke GetInterfaceState on org.rdk.NetworkManager with interface: "Invalid"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "Invalid"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_logging_level"></a>
### TestCase Name
NetworkManager_Logging_Level

### TestCase ID
NM_25

### TestCase Objective
Checks whether able to set and get various logging level

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get log level | Invoke GetLogLevel on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetLogLevel"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` current log level returned  |
| 2 | Set log level | Invoke SetLogLevel on org.rdk.NetworkManager with level: "<LEVEL_VALUE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetLogLevel", "params": {"level": "<LEVEL_VALUE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Log Level set successfully  |
| 3 | Get log level | Invoke GetLogLevel on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetLogLevel"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` returned value matches the iterated value set in the previous step  |

---

<a id="networkmanager_set_lowest_logging_level"></a>
### TestCase Name
NetworkManager_Set_Lowest_Logging_Level

### TestCase ID
NM_26

### TestCase Objective
Check if able to set and get the lowest logging level

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get log level | Invoke GetLogLevel on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetLogLevel"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` current log level returned  |
| 2 | Set log level | Invoke SetLogLevel on org.rdk.NetworkManager with level: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetLogLevel", "params": {"level": 0}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Log Level set successfully  |
| 3 | Get log level | Invoke GetLogLevel on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetLogLevel"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `level`: `0`  |

---

<a id="networkmanager_set_mid-range_logging_level"></a>
### TestCase Name
NetworkManager_Set_Mid-range_Logging_Level

### TestCase ID
NM_27

### TestCase Objective
Check if able to set and get the mid-range logging level

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get log level | Invoke GetLogLevel on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetLogLevel"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` current log level returned  |
| 2 | Set log level | Invoke SetLogLevel on org.rdk.NetworkManager with level: 2<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetLogLevel", "params": {"level": 2}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Log Level set successfully  |
| 3 | Get log level | Invoke GetLogLevel on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetLogLevel"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `level`: `2`  |

---

<a id="networkmanager_set_highest_logging_level"></a>
### TestCase Name
NetworkManager_Set_Highest_Logging_Level

### TestCase ID
NM_28

### TestCase Objective
Check if able to set and get the highest logging level

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get log level | Invoke GetLogLevel on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetLogLevel"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` current log level returned  |
| 2 | Set log level | Invoke SetLogLevel on org.rdk.NetworkManager with level: 4<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetLogLevel", "params": {"level": 4}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Log Level set successfully  |
| 3 | Get log level | Invoke GetLogLevel on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetLogLevel"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `level`: `4`  |

---

<a id="networkmanager_get_wifi_state"></a>
### TestCase Name
NetworkManager_Get_Wifi_State

### TestCase ID
NM_29

### TestCase Objective
Returns the current Wifi State

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get wifi state | Invoke GetWifiState on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetWifiState"}' http://127.0.0.1:9998/jsonrpc` | Verify that the WiFi state is returned successfully |

---

<a id="networkmanager_connect_wifi_and_get_wifi_state"></a>
### TestCase Name
NetworkManager_Connect_Wifi_And_Get_Wifi_State

### TestCase ID
NM_30

### TestCase Objective
Check the wifi state on connecting/disconnecting to the wifi ssid

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received and the SSID list is validated |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |
| 4 | Connect to WiFi network | Invoke WiFiConnect on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME>", passphrase: "<WIFI_PASSPHRASE>", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiConnect", "params": {"ssid": "<WIFI_SSID_NAME>", "passphrase": "<WIFI_PASSPHRASE>", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi connected successfully  |
| 5 | Check get connected SSID | Invoke GetConnectedSSID on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetConnectedSSID"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` connected SSID returned  |
| 6 | Check wifi state | Invoke GetWifiState on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetWifiState"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `state`: `5`, `status`: `WIFI_STATE_CONNECTED`  |
| 7 | Disconnect from WiFi network | Invoke WiFiDisconnect on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |
| 8 | Check wifi state | Invoke GetWifiState on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetWifiState"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `state`: `2`, `status`: `WIFI_STATE_DISCONNECTED`  |

---

<a id="networkmanager_set_single_connectivity_test_endpoints"></a>
### TestCase Name
NetworkManager_Set_Single_Connectivity_Test_Endpoints

### TestCase ID
NM_31

### TestCase Objective
Check if able to set the valid single test endpoint

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set connectivity endpoints | Invoke SetConnectivityTestEndpoints on org.rdk.NetworkManager with endpoints: "<CONNECTIVITY_TEST_ENDPOINTS>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetConnectivityTestEndpoints", "params": {"endpoints": "<CONNECTIVITY_TEST_ENDPOINTS>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that connectivity test endpoints are set successfully |

---

<a id="networkmanager_set_five_connectivity_test_endpoints"></a>
### TestCase Name
NetworkManager_Set_Five_Connectivity_Test_Endpoints

### TestCase ID
NM_32

### TestCase Objective
Check if able to set upto 5 endpoints

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set connectivity endpoints | Invoke SetConnectivityTestEndpoints on org.rdk.NetworkManager with endpoints: "<NETWORKMANAGER_MAX_CONNECTIVITY_TEST_ENDPOINTS>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetConnectivityTestEndpoints", "params": {"endpoints": "<NETWORKMANAGER_MAX_CONNECTIVITY_TEST_ENDPOINTS>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that connectivity test endpoints are set successfully |

---

<a id="networkmanager_get_wifi_state_after_connecting_to_wifi"></a>
### TestCase Name
NetworkManager_Get_Wifi_State_After_Connecting_To_Wifi

### TestCase ID
NM_33

### TestCase Objective
Check the wifi state after connecting to the wifi ssid

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received and the SSID list is validated |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |
| 4 | Connect to WiFi network | Invoke WiFiConnect on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME>", passphrase: "<WIFI_PASSPHRASE>", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiConnect", "params": {"ssid": "<WIFI_SSID_NAME>", "passphrase": "<WIFI_PASSPHRASE>", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi connected successfully  |
| 5 | Check wifi state | Invoke GetWifiState on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetWifiState"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `state`: `5`, `status`: `WIFI_STATE_CONNECTED`  |
| 6 | Check get connected SSID | Invoke GetConnectedSSID on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetConnectedSSID"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` connected SSID returned  |
| 7 | Disconnect from WiFi network | Invoke WiFiDisconnect on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

---

<a id="networkmanager_start_scan_and_get_wifi_state"></a>
### TestCase Name
NetworkManager_Start_Scan_And_Get_Wifi_State

### TestCase ID
NM_34

### TestCase Objective
Check the wifi state on scanning for the wifi

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received and the SSID list is validated |
| 3 | Check wifi state | Invoke GetWifiState on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetWifiState"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `state`: `2`, `status`: `WIFI_STATE_DISCONNECTED`  |
| 4 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |

---

<a id="networkmanager_get_wifi_state_on_connecting_to_invalid_wifi_ssid"></a>
### TestCase Name
NetworkManager_Get_Wifi_State_On_Connecting_To_Invalid_Wifi_SSID

### TestCase ID
NM_35

### TestCase Objective
Check the wifi state on connecting to the invalid wifi ssid

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received and the SSID list is validated |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |
| 4 | Connect to WiFi network | Invoke WiFiConnect on org.rdk.NetworkManager with ssid: "<WIFI_INVALID_SSID_NAME>", passphrase: "<WIFI_INVALID_PASSPHRASE>", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiConnect", "params": {"ssid": "<WIFI_INVALID_SSID_NAME>", "passphrase": "<WIFI_INVALID_PASSPHRASE>", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |
| 5 | Check wifi state | Invoke GetWifiState on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetWifiState"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `state`: `2`, `status`: `WIFI_STATE_DISCONNECTED`  |

---

<a id="networkmanager_setandget_connectivity_test_endpoints"></a>
### TestCase Name
NetworkManager_SetandGet_Connectivity_Test_Endpoints

### TestCase ID
NM_36

### TestCase Objective
Check GetConnectivityTestEndpoints method returns the correct test endpoint set using the SetConnectivityTestEndpoints method

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get connectivity test endpoints | Invoke GetConnectivityTestEndpoints on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetConnectivityTestEndpoints"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` connectivity test endpoints returned  |
| 2 | Set connectivity endpoints | Invoke SetConnectivityTestEndpoints on org.rdk.NetworkManager with endpoints: "<CONNECTIVITY_TEST_ENDPOINTS>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetConnectivityTestEndpoints", "params": {"endpoints": "<CONNECTIVITY_TEST_ENDPOINTS>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Connectivity Test Endpoints set successfully  |
| 3 | Get connectivity test endpoints | Invoke GetConnectivityTestEndpoints on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetConnectivityTestEndpoints"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` connectivity test endpoints returned  |

---

<a id="networkmanager_wifi_statechange_event_on_connecting_to_wifi"></a>
### TestCase Name
NetworkManager_WiFi_StateChange_Event_On_Connecting_To_Wifi

### TestCase ID
NM_37

### TestCase Objective
Check the wifi state change event on connecting to the wifi ssid

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received and the SSID list is validated |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |
| 4 | Connect to WiFi network | Invoke WiFiConnect on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME>", passphrase: "<WIFI_PASSPHRASE>", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiConnect", "params": {"ssid": "<WIFI_SSID_NAME>", "passphrase": "<WIFI_PASSPHRASE>", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi connected successfully  |
| 5 | Check on WiFiStateChange event | Listen for Event_On_WiFiStateChange event (wait 10s) | Verify that `success` : `true` `state`: `4`, `status`: `WIFI_STATE_CONNECTING`  |
| 6 | Check on WiFiStateChange event | Listen for Event_On_WiFiStateChange event | Verify that `success` : `true` `state`: `5`, `status`: `WIFI_STATE_CONNECTED`  |
| 7 | Check get connected SSID | Invoke GetConnectedSSID on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetConnectedSSID"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` connected SSID returned  |
| 8 | Disconnect from WiFi network | Invoke WiFiDisconnect on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

---

<a id="networkmanager_set_invalid_interface_state"></a>
### TestCase Name
NetworkManager_Set_Invalid_Interface_State

### TestCase ID
NM_38

### TestCase Objective
check if the SetInterfaceState method returns error on setting the invalid interface name

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set interface state | Invoke SetInterfaceState on org.rdk.NetworkManager with interface: "invalid"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "invalid", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_getinterfacestate_with_empty_parameter"></a>
### TestCase Name
NetworkManager_GetInterfaceState_With_Empty_Parameter

### TestCase ID
NM_39

### TestCase Objective
Check if the GetInterfaceState method returns an error when empty parameter is provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | GetInterfaceState with empty parameter | Invoke GetInterfaceState on org.rdk.NetworkManager with interface: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": ""}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_ping_invalid_endpoint"></a>
### TestCase Name
NetworkManager_Ping_Invalid_Endpoint

### TestCase ID
NM_40

### TestCase Objective
Pings the invalid endpoint

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Ping host expecting failure response (error case) | Invoke Ping on org.rdk.NetworkManager with endpoint: "<NETWORKMANAGER_INVALID_ENDPOINT>", ipversion: "IPv4"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.Ping", "params": {"endpoint": "<NETWORKMANAGER_INVALID_ENDPOINT>", "ipversion": "IPv4"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the ping fails with error `could not ping endpoint` for the invalid endpoint `<NETWORKMANAGER_INVALID_ENDPOINT>`  |

---

<a id="networkmanager_ping_endpoint_with_invalid_ipversion"></a>
### TestCase Name
NetworkManager_Ping_Endpoint_With_Invalid_IPVersion

### TestCase ID
NM_41

### TestCase Objective
Pings the endpoint with invalid ipversion

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Ping host expecting failure response (error case) | Invoke Ping on org.rdk.NetworkManager with endpoint: "<PING_IP>", ipversion: "invalid"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.Ping", "params": {"endpoint": "<PING_IP>", "ipversion": "invalid"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API returns the expected error message `Could not access requested service`  |

---

<a id="networkmanager_remove_invalid_ssid"></a>
### TestCase Name
NetworkManager_Remove_Invalid_SSID

### TestCase ID
NM_42

### TestCase Objective
Check if RemoveKnownSSID method returns an error when parameter is provided with invalid ssid

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Remove known SSID | Invoke RemoveKnownSSID on org.rdk.NetworkManager with ssid: "invalid"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.RemoveKnownSSID", "params": {"ssid": "invalid"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_remove_empty_ssid"></a>
### TestCase Name
NetworkManager_Remove_Empty_SSID

### TestCase ID
NM_43

### TestCase Objective
Check if RemoveKnownSSID method returns an error when parameter is provided with empty ssid

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Remove known SSID | Invoke RemoveKnownSSID on org.rdk.NetworkManager with ssid: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.RemoveKnownSSID", "params": {"ssid": ""}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Known SSID unregistered successfully  |

---

<a id="networkmanager_getinterfacestate_without_parameter"></a>
### TestCase Name
NetworkManager_GetInterfaceState_Without_Parameter

### TestCase ID
NM_44

### TestCase Objective
Check if the GetInterfaceState method returns an error when interface parameter is not provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | GetInterfaceState without parameter | Invoke GetInterfaceState on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_get_known_ssid"></a>
### TestCase Name
NetworkManager_Get_Known_SSID

### TestCase ID
NM_45

### TestCase Objective
Check if the GetKnownSSIDs method returns the connected SSID name

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received and the SSID list is validated |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |
| 4 | Connect to WiFi network | Invoke WiFiConnect on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME>", passphrase: "<WIFI_PASSPHRASE>", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiConnect", "params": {"ssid": "<WIFI_SSID_NAME>", "passphrase": "<WIFI_PASSPHRASE>", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi connected successfully  |
| 5 | Check get connected SSID | Invoke GetConnectedSSID on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetConnectedSSID"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` connected SSID returned  |
| 6 | Check get known SSID | Invoke GetKnownSSIDs on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetKnownSSIDs"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` known SSIDs list returned  |
| 7 | Disconnect from WiFi network | Invoke WiFiDisconnect on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

---

<a id="networkmanager_getipsettings_with_invalid_parameter"></a>
### TestCase Name
NetworkManager_GetIPSettings_With_Invalid_Parameter

### TestCase ID
NM_46

### TestCase Objective
Check if the GetIPSettings method returns an error when invalid interface parameter is provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | GetIPSettings with invalid parameter | Invoke GetIPSettings on org.rdk.NetworkManager with interface: "invalid", ipversion: "IPv4"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetIPSettings", "params": {"interface": "invalid", "ipversion": "IPv4"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_setinterfacestate_without_interface_parameter"></a>
### TestCase Name
NetworkManager_SetInterfaceState_Without_Interface_Parameter

### TestCase ID
NM_47

### TestCase Objective
Check if the SetInterfaceState method returns an error when interface parameter is not provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetInterfaceState without interface parameter | Invoke SetInterfaceState on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_setinterfacestate_with_invalid_parameters"></a>
### TestCase Name
NetworkManager_SetInterfaceState_With_Invalid_Parameters

### TestCase ID
NM_48

### TestCase Objective
Check if the SetInterfaceState method returns an error when both interface and enabled parameters are provided with invalid values

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetInterfaceState with invalid parameters | Invoke SetInterfaceState on org.rdk.NetworkManager with interface: "invalid", enabled: "invalid"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "invalid", "enabled": "invalid"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_add_and_remove_ssid"></a>
### TestCase Name
NetworkManager_Add_and_Remove_SSID

### TestCase ID
NM_49

### TestCase Objective
Check that an SSID can be added and then removed successfully

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get known SSID list | Invoke GetKnownSSIDs on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetKnownSSIDs"}' http://127.0.0.1:9998/jsonrpc` | Verify that known SSIDs are returned successfully |
| 2 | Remove known SSID | *(Conditional statement executed only if previous step condition is met)*<br>Invoke RemoveKnownSSID on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.RemoveKnownSSID", "params": {"ssid": "<WIFI_SSID_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Known SSID unregistered successfully  |
| 3 | Get known SSID list | *(Conditional statement executed only if previous step condition is met)*<br>Invoke GetKnownSSIDs on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetKnownSSIDs"}' http://127.0.0.1:9998/jsonrpc` | Verify that known SSIDs are returned successfully |
| 4 | Add to known SSID | Invoke AddToKnownSSIDs on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME>", passphrase: "<WIFI_PASSPHRASE>", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.AddToKnownSSIDs", "params": {"ssid": "<WIFI_SSID_NAME>", "passphrase": "<WIFI_PASSPHRASE>", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` To Known SSIDs registered successfully  |
| 5 | Get known SSID list | Invoke GetKnownSSIDs on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetKnownSSIDs"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` known SSIDs list returned  |
| 6 | Remove known SSID | Invoke RemoveKnownSSID on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.RemoveKnownSSID", "params": {"ssid": "<WIFI_SSID_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Known SSID unregistered successfully  |
| 7 | Get known SSID list | Invoke GetKnownSSIDs on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetKnownSSIDs"}' http://127.0.0.1:9998/jsonrpc` | Verify that known SSIDs are returned successfully |

---

<a id="networkmanager_setstunendpoint_with_invalid_endpoint"></a>
### TestCase Name
NetworkManager_SetStunEndpoint_With_Invalid_Endpoint

### TestCase ID
NM_50

### TestCase Objective
Check if the SetStunEndpoint method throws an error when an invalid endpoint parameter is passed

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetStunEndpoint with invalid endpoint | Invoke SetStunEndpoint on org.rdk.NetworkManager with endpoint: "<NETWORKMANAGER_INVALID_ENDPOINT>", port: "<NETWORKMANAGER_TEST_PORT>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetStunEndpoint", "params": {"endpoint": "<NETWORKMANAGER_INVALID_ENDPOINT>", "port": "<NETWORKMANAGER_TEST_PORT>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_setstunendpoint_with_invalid_port"></a>
### TestCase Name
NetworkManager_SetStunEndpoint_With_Invalid_Port

### TestCase ID
NM_51

### TestCase Objective
Check if the SetStunEndpoint method throws an error when an invalid port parameter is passed

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetStunEndpoint with invalid port | Invoke SetStunEndpoint on org.rdk.NetworkManager with endpoint: "<NETWORKMANAGER_TEST_IPADDRESS>", port: "<NETWORKMANAGER_INVALID_PORT>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetStunEndpoint", "params": {"endpoint": "<NETWORKMANAGER_TEST_IPADDRESS>", "port": "<NETWORKMANAGER_INVALID_PORT>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_setstunendpoint_without_endpoint"></a>
### TestCase Name
NetworkManager_SetStunEndpoint_Without_Endpoint

### TestCase ID
NM_52

### TestCase Objective
Check if the SetStunEndpoint method throws an error when endpoint parameter is not passed

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetStunEndpoint without endpoint | Invoke SetStunEndpoint on org.rdk.NetworkManager with port: "<NETWORKMANAGER_TEST_PORT>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetStunEndpoint", "params": {"port": "<NETWORKMANAGER_TEST_PORT>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_setstunendpoint_without_port"></a>
### TestCase Name
NetworkManager_SetStunEndpoint_Without_Port

### TestCase ID
NM_53

### TestCase Objective
Check if the SetStunEndpoint method throws an error when port parameter is not passed

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetStunEndpoint without port | Invoke SetStunEndpoint on org.rdk.NetworkManager with endpoint: "<NETWORKMANAGER_TEST_IPADDRESS>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetStunEndpoint", "params": {"endpoint": "<NETWORKMANAGER_TEST_IPADDRESS>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_setstunendpoint_without_parameters"></a>
### TestCase Name
NetworkManager_SetStunEndpoint_Without_Parameters

### TestCase ID
NM_54

### TestCase Objective
Check if the SetStunEndpoint method throws an error when parameters are not passed

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetStunEndpoint without parameters | Invoke SetStunEndpoint on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetStunEndpoint"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_addtoknownssids_with_empty_ssid"></a>
### TestCase Name
NetworkManager_AddToKnownSSIDs_With_Empty_SSID

### TestCase ID
NM_55

### TestCase Objective
Check if the AddToKnownSSIDs method returns an error when the SSID parameter is empty

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | AddToKnownSSIDs with empty SSID | Invoke AddToKnownSSIDs on org.rdk.NetworkManager with ssid: "", passphrase: "<WIFI_PASSPHRASE>", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.AddToKnownSSIDs", "params": {"ssid": "", "passphrase": "<WIFI_PASSPHRASE>", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_addtoknownssids_with_empty_passphrase"></a>
### TestCase Name
NetworkManager_AddToKnownSSIDs_With_Empty_Passphrase

### TestCase ID
NM_56

### TestCase Objective
Check if the AddToKnownSSIDs method returns an error when the passphrase parameter is empty

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | AddToKnownSSIDs with empty passphrase | Invoke AddToKnownSSIDs on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME>", passphrase: "", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.AddToKnownSSIDs", "params": {"ssid": "<WIFI_SSID_NAME>", "passphrase": "", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_addtoknownssids_with_empty_ssid_passphrase"></a>
### TestCase Name
NetworkManager_AddToKnownSSIDs_With_Empty_SSID_Passphrase

### TestCase ID
NM_57

### TestCase Objective
Check if the AddToKnownSSIDs method returns an error when the SSID and passphrase parameters are empty

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | AddToKnownSSIDs with empty SSID passphrase | Invoke AddToKnownSSIDs on org.rdk.NetworkManager with ssid: "", passphrase: "", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.AddToKnownSSIDs", "params": {"ssid": "", "passphrase": "", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_addtoknownssids_without_parameters"></a>
### TestCase Name
NetworkManager_AddToKnownSSIDs_Without_Parameters

### TestCase ID
NM_58

### TestCase Objective
Check if the AddToKnownSSIDs method returns an error when parameters are not provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | AddToKnownSSIDs without parameters | Invoke AddToKnownSSIDs on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.AddToKnownSSIDs"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_setipsettings_with_empty_interface"></a>
### TestCase Name
NetworkManager_SetIPSettings_With_Empty_Interface

### TestCase ID
NM_59

### TestCase Objective
Check if the SetIPSettings method returns an error when the interface parameter is empty

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetIPSettings with empty interface | Invoke SetIPSettings on org.rdk.NetworkManager with interface: "", ipversion: "<NETWORKMANAGER_TEST_IPVERSION>", autoconfig: "<NETWORKMANAGER_TEST_AUTOCONFIG>", ipaddress: "<NETWORKMANAGER_TEST_IPADDRESS>", prefix: "<NETWORKMANAGER_TEST_PREFIX>", gateway: "<NETWORKMANAGER_TEST_GATEWAY>", primarydns: "<NETWORKMANAGER_TEST_PRIMARY_DNS>", secondarydns: "<NETWORKMANAGER_TEST_SECONDARY_DNS>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetIPSettings", "params": {"interface": "", "ipversion": "<NETWORKMANAGER_TEST_IPVERSION>", "autoconfig": "<NETWORKMANAGER_TEST_AUTOCONFIG>", "ipaddress": "<NETWORKMANAGER_TEST_IPADDRESS>", "prefix": "<NETWORKMANAGER_TEST_PREFIX>", "gateway": "<NETWORKMANAGER_TEST_GATEWAY>", "primarydns": "<NETWORKMANAGER_TEST_PRIMARY_DNS>", "secondarydns": "<NETWORKMANAGER_TEST_SECONDARY_DNS>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_setipsettings_with_invalid_interface"></a>
### TestCase Name
NetworkManager_SetIPSettings_With_Invalid_Interface

### TestCase ID
NM_60

### TestCase Objective
Check if the SetIPSettings method returns an error when the interface parameter is invalid

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetIPSettings with invalid interface | Invoke SetIPSettings on org.rdk.NetworkManager with interface: "invalid", ipversion: "<NETWORKMANAGER_TEST_IPVERSION>", autoconfig: "<NETWORKMANAGER_TEST_AUTOCONFIG>", ipaddress: "<NETWORKMANAGER_TEST_IPADDRESS>", prefix: "<NETWORKMANAGER_TEST_PREFIX>", gateway: "<NETWORKMANAGER_TEST_GATEWAY>", primarydns: "<NETWORKMANAGER_TEST_PRIMARY_DNS>", secondarydns: "<NETWORKMANAGER_TEST_SECONDARY_DNS>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetIPSettings", "params": {"interface": "invalid", "ipversion": "<NETWORKMANAGER_TEST_IPVERSION>", "autoconfig": "<NETWORKMANAGER_TEST_AUTOCONFIG>", "ipaddress": "<NETWORKMANAGER_TEST_IPADDRESS>", "prefix": "<NETWORKMANAGER_TEST_PREFIX>", "gateway": "<NETWORKMANAGER_TEST_GATEWAY>", "primarydns": "<NETWORKMANAGER_TEST_PRIMARY_DNS>", "secondarydns": "<NETWORKMANAGER_TEST_SECONDARY_DNS>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_setipsettings_with_empty_ipversion"></a>
### TestCase Name
NetworkManager_SetIPSettings_With_Empty_Ipversion

### TestCase ID
NM_61

### TestCase Objective
Check if the SetIPSettings method returns an error when the ipversion parameter is empty

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetIPSettings with empty ipversion | Invoke SetIPSettings on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_TEST_INTERFACE>", ipversion: "", autoconfig: "<NETWORKMANAGER_TEST_AUTOCONFIG>", ipaddress: "<NETWORKMANAGER_TEST_IPADDRESS>", prefix: "<NETWORKMANAGER_TEST_PREFIX>", gateway: "<NETWORKMANAGER_TEST_GATEWAY>", primarydns: "<NETWORKMANAGER_TEST_PRIMARY_DNS>", secondarydns: "<NETWORKMANAGER_TEST_SECONDARY_DNS>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetIPSettings", "params": {"interface": "<NETWORKMANAGER_TEST_INTERFACE>", "ipversion": "", "autoconfig": "<NETWORKMANAGER_TEST_AUTOCONFIG>", "ipaddress": "<NETWORKMANAGER_TEST_IPADDRESS>", "prefix": "<NETWORKMANAGER_TEST_PREFIX>", "gateway": "<NETWORKMANAGER_TEST_GATEWAY>", "primarydns": "<NETWORKMANAGER_TEST_PRIMARY_DNS>", "secondarydns": "<NETWORKMANAGER_TEST_SECONDARY_DNS>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_setipsettings_with_invalid_ipversion"></a>
### TestCase Name
NetworkManager_SetIPSettings_With_Invalid_Ipversion

### TestCase ID
NM_62

### TestCase Objective
Check if the SetIPSettings method returns an error when the ipversion parameter is invalid

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetIPSettings with invalid ipversion | Invoke SetIPSettings on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_TEST_INTERFACE>", ipversion: "invalid", autoconfig: "<NETWORKMANAGER_TEST_AUTOCONFIG>", ipaddress: "<NETWORKMANAGER_TEST_IPADDRESS>", prefix: "<NETWORKMANAGER_TEST_PREFIX>", gateway: "<NETWORKMANAGER_TEST_GATEWAY>", primarydns: "<NETWORKMANAGER_TEST_PRIMARY_DNS>", secondarydns: "<NETWORKMANAGER_TEST_SECONDARY_DNS>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetIPSettings", "params": {"interface": "<NETWORKMANAGER_TEST_INTERFACE>", "ipversion": "invalid", "autoconfig": "<NETWORKMANAGER_TEST_AUTOCONFIG>", "ipaddress": "<NETWORKMANAGER_TEST_IPADDRESS>", "prefix": "<NETWORKMANAGER_TEST_PREFIX>", "gateway": "<NETWORKMANAGER_TEST_GATEWAY>", "primarydns": "<NETWORKMANAGER_TEST_PRIMARY_DNS>", "secondarydns": "<NETWORKMANAGER_TEST_SECONDARY_DNS>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_setipsettings_with_invalid_ipaddress"></a>
### TestCase Name
NetworkManager_SetIPSettings_With_Invalid_Ipaddress

### TestCase ID
NM_63

### TestCase Objective
Check if the SetIPSettings method returns an error when the ipaddress parameter is invalid

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetIPSettings with invalid ipaddress | Invoke SetIPSettings on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_TEST_INTERFACE>", ipversion: "<NETWORKMANAGER_TEST_IPVERSION>", autoconfig: "<NETWORKMANAGER_TEST_AUTOCONFIG>", ipaddress: "<NETWORKMANAGER_INVALID_ENDPOINT>", prefix: "<NETWORKMANAGER_TEST_PREFIX>", gateway: "<NETWORKMANAGER_TEST_GATEWAY>", primarydns: "<NETWORKMANAGER_TEST_PRIMARY_DNS>", secondarydns: "<NETWORKMANAGER_TEST_SECONDARY_DNS>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetIPSettings", "params": {"interface": "<NETWORKMANAGER_TEST_INTERFACE>", "ipversion": "<NETWORKMANAGER_TEST_IPVERSION>", "autoconfig": "<NETWORKMANAGER_TEST_AUTOCONFIG>", "ipaddress": "<NETWORKMANAGER_INVALID_ENDPOINT>", "prefix": "<NETWORKMANAGER_TEST_PREFIX>", "gateway": "<NETWORKMANAGER_TEST_GATEWAY>", "primarydns": "<NETWORKMANAGER_TEST_PRIMARY_DNS>", "secondarydns": "<NETWORKMANAGER_TEST_SECONDARY_DNS>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_setipsettings_with_invalid_gateway"></a>
### TestCase Name
NetworkManager_SetIPSettings_With_Invalid_Gateway

### TestCase ID
NM_64

### TestCase Objective
Check if the SetIPSettings method returns an error when the gateway parameter is invalid

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetIPSettings with invalid gateway | Invoke SetIPSettings on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_TEST_INTERFACE>", ipversion: "<NETWORKMANAGER_TEST_IPVERSION>", autoconfig: "<NETWORKMANAGER_TEST_AUTOCONFIG>", ipaddress: "<NETWORKMANAGER_TEST_IPADDRESS>", prefix: "<NETWORKMANAGER_TEST_PREFIX>", gateway: "<NETWORKMANAGER_INVALID_ENDPOINT>", primarydns: "<NETWORKMANAGER_TEST_PRIMARY_DNS>", secondarydns: "<NETWORKMANAGER_TEST_SECONDARY_DNS>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetIPSettings", "params": {"interface": "<NETWORKMANAGER_TEST_INTERFACE>", "ipversion": "<NETWORKMANAGER_TEST_IPVERSION>", "autoconfig": "<NETWORKMANAGER_TEST_AUTOCONFIG>", "ipaddress": "<NETWORKMANAGER_TEST_IPADDRESS>", "prefix": "<NETWORKMANAGER_TEST_PREFIX>", "gateway": "<NETWORKMANAGER_INVALID_ENDPOINT>", "primarydns": "<NETWORKMANAGER_TEST_PRIMARY_DNS>", "secondarydns": "<NETWORKMANAGER_TEST_SECONDARY_DNS>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_setipsettings_with_invalid_primarydns"></a>
### TestCase Name
NetworkManager_SetIPSettings_With_Invalid_PrimaryDNS

### TestCase ID
NM_65

### TestCase Objective
Check if the SetIPSettings method returns an error when the primarydns parameter is invalid

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetIPSettings with invalid PrimaryDNS | Invoke SetIPSettings on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_TEST_INTERFACE>", ipversion: "<NETWORKMANAGER_TEST_IPVERSION>", autoconfig: "<NETWORKMANAGER_TEST_AUTOCONFIG>", ipaddress: "<NETWORKMANAGER_TEST_IPADDRESS>", prefix: "<NETWORKMANAGER_TEST_PREFIX>", gateway: "<NETWORKMANAGER_TEST_GATEWAY>", primarydns: "<NETWORKMANAGER_INVALID_ENDPOINT>", secondarydns: "<NETWORKMANAGER_TEST_SECONDARY_DNS>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetIPSettings", "params": {"interface": "<NETWORKMANAGER_TEST_INTERFACE>", "ipversion": "<NETWORKMANAGER_TEST_IPVERSION>", "autoconfig": "<NETWORKMANAGER_TEST_AUTOCONFIG>", "ipaddress": "<NETWORKMANAGER_TEST_IPADDRESS>", "prefix": "<NETWORKMANAGER_TEST_PREFIX>", "gateway": "<NETWORKMANAGER_TEST_GATEWAY>", "primarydns": "<NETWORKMANAGER_INVALID_ENDPOINT>", "secondarydns": "<NETWORKMANAGER_TEST_SECONDARY_DNS>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_setipsettings_with_invalid_secondarydns"></a>
### TestCase Name
NetworkManager_SetIPSettings_With_Invalid_SecondaryDNS

### TestCase ID
NM_66

### TestCase Objective
Check if the SetIPSettings method returns an error when the secondarydns parameter is invalid

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | SetIPSettings with invalid SecondaryDNS | Invoke SetIPSettings on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_TEST_INTERFACE>", ipversion: "<NETWORKMANAGER_TEST_IPVERSION>", autoconfig: "<NETWORKMANAGER_TEST_AUTOCONFIG>", ipaddress: "<NETWORKMANAGER_TEST_IPADDRESS>", prefix: "<NETWORKMANAGER_TEST_PREFIX>", gateway: "<NETWORKMANAGER_TEST_GATEWAY>", primarydns: "<NETWORKMANAGER_TEST_PRIMARY_DNS>", secondarydns: "<NETWORKMANAGER_INVALID_ENDPOINT>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetIPSettings", "params": {"interface": "<NETWORKMANAGER_TEST_INTERFACE>", "ipversion": "<NETWORKMANAGER_TEST_IPVERSION>", "autoconfig": "<NETWORKMANAGER_TEST_AUTOCONFIG>", "ipaddress": "<NETWORKMANAGER_TEST_IPADDRESS>", "prefix": "<NETWORKMANAGER_TEST_PREFIX>", "gateway": "<NETWORKMANAGER_TEST_GATEWAY>", "primarydns": "<NETWORKMANAGER_TEST_PRIMARY_DNS>", "secondarydns": "<NETWORKMANAGER_INVALID_ENDPOINT>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_ssid_frequency_checker_2.4ghz"></a>
### TestCase Name
NetworkManager_SSID_Frequency_Checker_2.4GHz

### TestCase ID
NM_67

### TestCase Objective
Scan for 2.4GHz SSIDs and verify that all SSIDs listed in the onAvailableSSIDs event are on the 2.4GHz band

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager with frequencies: ["2.4"]<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan", "params": {"frequencies": ["2.4"]}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received with `2.4` found in the scanned SSID list |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |

---

<a id="networkmanager_ssid_frequency_checker_5ghz"></a>
### TestCase Name
NetworkManager_SSID_Frequency_Checker_5GHz

### TestCase ID
NM_68

### TestCase Objective
Scan for 5GHz SSIDs and verify that all SSIDs listed in the onAvailableSSIDs event are on the 5GHz band

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager with frequencies: ["5"]<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan", "params": {"frequencies": ["5"]}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received with `5` found in the scanned SSID list |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |

---

<a id="networkmanager_scan_specific_ssid_2.4ghz"></a>
### TestCase Name
NetworkManager_Scan_Specific_SSID_2.4GHz

### TestCase ID
NM_69

### TestCase Objective
This test case checks if NetworkManager can scan for a specific SSID on the 2.4GHz band and confirm its presence

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager with ssids: ["<WIFI_SSID_NAME>"], frequencies: ["2.4"]<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan", "params": {"frequencies": ["2.4"], "ssids": ["<WIFI_SSID_NAME>"]}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received and the SSID list is validated |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |

---

<a id="networkmanager_scan_specific_ssid_5ghz"></a>
### TestCase Name
NetworkManager_Scan_Specific_SSID_5GHz

### TestCase ID
NM_70

### TestCase Objective
This test case checks if NetworkManager can scan for a specific SSID on the 5GHz band and confirm its presence

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get interface state | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 2 | Set interface state | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` Interface State set successfully  |
| 3 | Get interface state | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` `enabled` state returned  |
| 4 | Disconnect from WiFi network | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi disconnected successfully  |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start wifi scan | Invoke StartWiFiScan on org.rdk.NetworkManager with ssids: ["<WIFI_SSID_NAME_5GHZ>"], frequencies: ["5"]<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StartWiFiScan", "params": {"frequencies": ["5"], "ssids": ["<WIFI_SSID_NAME_5GHZ>"]}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan started successfully  |
| 2 | Check on AvailableSSIDs event | Listen for Event_On_AvailableSSIDs event (wait 5s) | Ensure the `onAvailableSSIDs` event is received and the SSID list is validated |
| 3 | Stop wifi scan | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` WiFi Scan stopped successfully  |

---

<a id="networkmanager_trace_empty_endpoint"></a>
### TestCase Name
NetworkManager_Trace_Empty_Endpoint

### TestCase ID
NM_71

### TestCase Objective
Traces the empty endpoint

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Trace empty endpoint | Invoke Trace on org.rdk.NetworkManager with endpoint: "", ipversion: "IPv4", packets: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.Trace", "params": {"endpoint": "", "ipversion": "IPv4", "packets": 10}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_trace_without_parameter"></a>
### TestCase Name
NetworkManager_Trace_Without_Parameter

### TestCase ID
NM_72

### TestCase Objective
Check if the Trace method returns an error when parameters are not provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Trace without parameter | Invoke Trace on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.Trace"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_wifi_connect_without_parameter"></a>
### TestCase Name
NetworkManager_Wifi_Connect_Without_Parameter

### TestCase ID
NM_73

### TestCase Objective
Check if the WifiConnect method returns an error when parameter is not provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Wifi connect without parameter | Invoke WiFiConnect on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiConnect"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` is `false` (expected error response)  |

---

<a id="networkmanager_get_public_ipv6_ip"></a>
### TestCase Name
NetworkManager_Get_Public_IPv6_IP

### TestCase ID
NM_74

### TestCase Objective
Validate public IPv6 IP address of the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get public IPv6 IP | Invoke GetPublicIP on org.rdk.NetworkManager with ipversion: "IPv6"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetPublicIP", "params": {"ipversion": "IPv6"}}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` public IP address returned  |

---

<a id="networkmanager_internet_ipv6_connectivity"></a>
### TestCase Name
NetworkManager_Internet_IPv6_Connectivity

### TestCase ID
NM_75

### TestCase Objective
Seeks whether the device has internet connectivity

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Internet IPv6 connectivity | Invoke IsConnectedToInternet on org.rdk.NetworkManager with ipversion: "IPv6"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.IsConnectedToInternet", "params": {"ipversion": "IPv6"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API returns `true` as the expected result  |

---

<a id="networkmanager_get_ipsettings_ipv6"></a>
### TestCase Name
NetworkManager_Get_IPSettings_IPv6

### TestCase ID
NM_76

### TestCase Objective
Gets the IP setting for the given interface

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get IP settings for network interface | Invoke GetIPSettings on org.rdk.NetworkManager with interface: "<NETWORKMANAGER_INTERFACE_DETAILS>", ipversion: "IPv6"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetIPSettings", "params": {"interface": "<NETWORKMANAGER_INTERFACE_DETAILS>", "ipversion": "IPv6"}}' http://127.0.0.1:9998/jsonrpc` | Verify that IP settings are returned successfully |

---

<a id="networkmanager_primary_interface_after_lightsleep"></a>
### TestCase Name
NetworkManager_Primary_Interface_After_LightSleep

### TestCase ID
NM_77

### TestCase Objective
Checks the primary interface after the device has been put in sleep mode and then woken up

### TestCase Pre-condition

#### TestCase Pre-condition 1: Activate_System_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of System plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.System"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate System plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.System"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check active status of System plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.System"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check power state | Invoke getPowerState on org.rdk.System<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.System.1.getPowerState"}' http://127.0.0.1:9998/jsonrpc` | Verify that the power state is returned successfully |
| 2 | Set power state | *(Conditional statement executed only if previous step condition is met)*<br>Invoke setPowerState on org.rdk.System with standbyReason: "<value>", powerState: "ON"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.System.1.setPowerState", "params": {"standbyReason": "<value>", "powerState": "ON"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the power state is set successfully |
| 3 | Get device interfaces | Invoke GetAvailableInterfaces on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetAvailableInterfaces"}' http://127.0.0.1:9998/jsonrpc` | Verify that the available interfaces are returned successfully |
| 4 | Get Primary/Default interface | Invoke GetPrimaryInterface on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetPrimaryInterface"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` returned `interface` is one of the values retrieved in step 3  |
| 5 | Set power state | Invoke setPowerState on org.rdk.System with standbyReason: "<value>", powerState: "STANDBY"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.System.1.setPowerState", "params": {"standbyReason": "<value>", "powerState": "STANDBY"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the power state is set successfully |
| 6 | Get power state | Invoke getPowerState on org.rdk.System<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.System.1.getPowerState"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned power state is `STANDBY` as expected  |
| 7 | Set power state | Invoke setPowerState on org.rdk.System with standbyReason: "<value>", powerState: "ON"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.System.1.setPowerState", "params": {"standbyReason": "<value>", "powerState": "ON"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the power state is set successfully |
| 8 | Get power state | Invoke getPowerState on org.rdk.System<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.System.1.getPowerState"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned power state is `ON` as expected  |
| 9 | Get Primary/Default interface | Invoke GetPrimaryInterface on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetPrimaryInterface"}' http://127.0.0.1:9998/jsonrpc` | Verify that `success` : `true` primary interface matches value from step 4  |

### TestCase Post-condition

#### TestCase Post-condition 1: Reverting_PowerState_ON

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check power state | Get Power State from System<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.System.1.getPowerState"}' http://127.0.0.1:9998/jsonrpc` | Verify that the power state is returned successfully |
| 2 | Set power state | *(Conditional statement executed only if previous step condition is met)*<br>Set Power State on System<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.System.1.setPowerState", "params": {"standbyReason": "<value>", "powerState": "ON"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the power state is set successfully |
---

<a id="networkmanager_connect_to_known_ssid_2-4ghz"></a>
### TestCase Name
NetworkManager_Connect_To_Known_SSID_2.4GHz

### TestCase ID
NM_78

### TestCase Objective
Connects to a known 2.4GHz SSID and checks the connection status

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get Interface State | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 2 | Set Interface State | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that interface state is set successfully |
| 3 | Get Interface State | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 4 | Wifi Disconnect | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that wifi is disconnected successfully |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get known SSIDs | Invoke GetKnownSSIDs on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetKnownSSIDs"}' http://127.0.0.1:9998/jsonrpc` | Verify that the known ssids is returned successfully |
| 2 | Remove known SSID | *(Conditional statement executed only if previous step condition is met)*<br>Invoke RemoveKnownSSID on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.RemoveKnownSSID", "params": {"ssid": "<WIFI_SSID_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that known ssid is unregistered successfully |
| 3 | Get known SSIDs | *(Conditional statement executed only if previous step condition is met)*<br>Invoke GetKnownSSIDs on org.rdk.NetworkManager (wait 3 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetKnownSSIDs"}' http://127.0.0.1:9998/jsonrpc` | Verify that the known ssids is returned successfully |
| 4 | Add to known SSIDs | Invoke AddToKnownSSIDs on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME>", passphrase: "<WIFI_PASSPHRASE>", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.AddToKnownSSIDs", "params": {"ssid": "<WIFI_SSID_NAME>", "passphrase": "<WIFI_PASSPHRASE>", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that to known ssids is registered successfully |
| 5 | Get known SSIDs | Invoke GetKnownSSIDs on org.rdk.NetworkManager (wait 2 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetKnownSSIDs"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and known SSIDs list returned |
| 6 | Connect to known SSID | Invoke ConnectToKnownSSID on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME>" (wait 3 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.ConnectToKnownSSID", "params": {"ssid": "<WIFI_SSID_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that to known ssid connection is established successfully |
| 7 | Listen for WiFi state change event | Listen for `Event_On_WiFiStateChange` event and wait up to 10 second(s) | API should return `success`: `true` and `state`: `5`, `status`: `WIFI_STATE_CONNECTED` |
| 8 | Get connected SSID | Invoke GetConnectedSSID on org.rdk.NetworkManager (wait 5 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetConnectedSSID"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and connected SSID returned |
| 9 | WiFi disconnect | Invoke WiFiDisconnect on org.rdk.NetworkManager (wait 3 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that wifi is disconnected successfully |
| 10 | Listen for WiFi state change event | Listen for `Event_On_WiFiStateChange` event and wait up to 10 second(s) | API should return `success`: `true` and `state`: `2`, `status`: `WIFI_STATE_DISCONNECTED` |


---

<a id="networkmanager_connect_to_known_ssid_5ghz"></a>
### TestCase Name
NetworkManager_Connect_To_Known_SSID_5GHz

### TestCase ID
NM_79

### TestCase Objective
Connects to a known 5GHz SSID and checks the connection

### TestCase Pre-condition

#### TestCase Pre-condition 1: Enable_Wifi_Interface

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get Interface State | Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 2 | Set Interface State | *(Conditional statement executed only if previous step condition is met)*<br>Set Interface State on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "wlan0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that interface state is set successfully |
| 3 | Get Interface State | *(Conditional statement executed only if previous step condition is met)*<br>Get Interface State from NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "wlan0"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 4 | Wifi Disconnect | Wi Fi Disconnect on NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that wifi is disconnected successfully |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get known SSIDs | Invoke GetKnownSSIDs on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetKnownSSIDs"}' http://127.0.0.1:9998/jsonrpc` | Verify that the known ssids is returned successfully |
| 2 | Remove known SSID | *(Conditional statement executed only if previous step condition is met)*<br>Invoke RemoveKnownSSID on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME_5GHZ>" (wait 5 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.RemoveKnownSSID", "params": {"ssid": "<WIFI_SSID_NAME_5GHZ>"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that known ssid is unregistered successfully |
| 3 | Get known SSIDs | *(Conditional statement executed only if previous step condition is met)*<br>Invoke GetKnownSSIDs on org.rdk.NetworkManager (wait 3 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetKnownSSIDs"}' http://127.0.0.1:9998/jsonrpc` | Verify that the known ssids is returned successfully |
| 4 | Add to known SSIDs | Invoke AddToKnownSSIDs on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME_5GHZ>", passphrase: "<WIFI_PASSPHRASE_5GHZ>", security: "<WIFI_SECURITY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.AddToKnownSSIDs", "params": {"ssid": "<WIFI_SSID_NAME_5GHZ>", "passphrase": "<WIFI_PASSPHRASE_5GHZ>", "security": "<WIFI_SECURITY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that to known ssids is registered successfully |
| 5 | Get known SSIDs | Invoke GetKnownSSIDs on org.rdk.NetworkManager (wait 2 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetKnownSSIDs"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and known SSIDs list returned |
| 6 | Connect to known SSID | Invoke ConnectToKnownSSID on org.rdk.NetworkManager with ssid: "<WIFI_SSID_NAME_5GHZ>" (wait 3 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.ConnectToKnownSSID", "params": {"ssid": "<WIFI_SSID_NAME_5GHZ>"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that to known ssid connection is established successfully |
| 7 | Listen for WiFi state change event | Listen for `Event_On_WiFiStateChange` event and wait up to 10 second(s) | API should return `success`: `true` and `state`: `5`, `status`: `WIFI_STATE_CONNECTED` |
| 8 | Get connected SSID | Invoke GetConnectedSSID on org.rdk.NetworkManager (wait 5 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetConnectedSSID"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and connected SSID returned |
| 9 | WiFi disconnect | Invoke WiFiDisconnect on org.rdk.NetworkManager (wait 3 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that wifi is disconnected successfully |
| 10 | Listen for WiFi state change event | Listen for `Event_On_WiFiStateChange` event and wait up to 10 second(s) | API should return `success`: `true` and `state`: `2`, `status`: `WIFI_STATE_DISCONNECTED` |


---

<a id="networkmanager_set_host_name"></a>
### TestCase Name
NetworkManager_Set_Host_Name

### TestCase ID
NM_80

### TestCase Objective
To configure a custom DHCP hostname instead of the default (which is typically the default hostname)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set hostname | Invoke SetHostname on org.rdk.NetworkManager with hostname: "MyDevice"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetHostname", "params": {"hostname": "MyDevice"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that hostname is set successfully |


---

<a id="networkmanager_activatedeactivate_event_test"></a>
### TestCase Name
NetworkManager_ActivateDeactivate_Event_Test

### TestCase ID
NM_81

### TestCase Objective
Validates statechange event on activating/deactivating the plugin

### TestCase Pre-condition

#### TestCase Pre-condition 1: Activate_Plugins

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Deactivate network plugin | Invoke deactivate on Controller with callsign: "org.rdk.NetworkManager"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the feature is disabled successfully |
| 2 | Check state change event | Listen for Event_Controller_State_Changed event (wait 2s) | Verify that the `statechange` event is received for callsign `org.rdk.networkmanager` with state `"deactivated"` |
| 3 | Check plugin active status | Invoke status on Controller for org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |
| 4 | Activate network plugin | Invoke activate on Controller with callsign: "org.rdk.NetworkManager"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the feature is enabled successfully |
| 5 | Check state change event | Listen for Event_Controller_State_Changed event (wait 2s) | Verify that the `statechange` event is received for callsign `org.rdk.networkmanager` with state `"activated"` |
| 6 | Check plugin active status | Invoke status on Controller for org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

---

<a id="networkmanager_wifi_connect_error"></a>
### TestCase Name
NetworkManager_Wifi_Connect_Error

### TestCase ID
NM_82

### TestCase Objective
Verify that the WifiConnect method returns an error when the plugin is in a deactivated state

### TestCase Pre-condition

#### TestCase Pre-condition 1: Activate_Plugins

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Deactivate NetworkManager plugin | Invoke deactivate on Controller with callsign: "org.rdk.NetworkManager"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the feature is disabled successfully |
| 2 | Check state change event | Listen for Event_Controller_State_Changed event (wait 2s) | Verify that the `statechange` event is received for callsign `org.rdk.networkmanager` with state `"deactivated"` |
| 3 | Check plugin active status | Invoke status on Controller for org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |
| 4 | Check NetworkManager wifi connect API response | Invoke WiFiConnect on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiConnect"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error `Service is not active` / `ERROR_UNAVAILABLE` / `The service is in an illegal state!!!.` |
| 5 | Activate NetworkManager plugin | Invoke activate on Controller with callsign: "org.rdk.NetworkManager"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the feature is enabled successfully |
| 6 | Check state change event | Listen for Event_Controller_State_Changed event (wait 2s) | Verify that the `statechange` event is received for callsign `org.rdk.networkmanager` with state `"activated"` |
| 7 | Check plugin active status | Invoke status on Controller for org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

---

<a id="networkmanager_getavailableinterfaces_error"></a>
### TestCase Name
NetworkManager_GetAvailableInterfaces_Error

### TestCase ID
NM_83

### TestCase Objective
Check if the GetAvailableInterfaces method returns an error when the plugin is in a deactivated state

### TestCase Pre-condition

#### TestCase Pre-condition 1: Deactivate_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Deactivate plugin | *(Conditional statement executed only if previous step condition is met)*<br>Deactivate NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is deactivated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if previous step condition is met)*<br>Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check GetAvailableInterfaces API response | Invoke GetAvailableInterfaces on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetAvailableInterfaces"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error `Service is not active` / `ERROR_UNAVAILABLE` / `The service is in an illegal state!!!.` |

---

<a id="networkmanager_getprimaryinterface_error"></a>
### TestCase Name
NetworkManager_GetPrimaryInterface_Error

### TestCase ID
NM_84

### TestCase Objective
Check if the GetPrimaryInterface method returns an error when the plugin is in a deactivated state

### TestCase Pre-condition

#### TestCase Pre-condition 1: Deactivate_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Deactivate plugin | *(Conditional statement executed only if previous step condition is met)*<br>Deactivate NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is deactivated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if previous step condition is met)*<br>Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check GetPrimaryInterface API response | Invoke GetPrimaryInterface on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetPrimaryInterface"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error `Service is not active` / `ERROR_UNAVAILABLE` / `The service is in an illegal state!!!.` |

---

<a id="networkmanager_getpublicip_error"></a>
### TestCase Name
NetworkManager_GetPublicIP_Error

### TestCase ID
NM_85

### TestCase Objective
Check if the GetPublicIP method returns an error when the plugin is in a deactivated state

### TestCase Pre-condition

#### TestCase Pre-condition 1: Deactivate_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Deactivate plugin | *(Conditional statement executed only if previous step condition is met)*<br>Deactivate NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is deactivated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if previous step condition is met)*<br>Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check GetPublicIP API response | Invoke GetPublicIP on org.rdk.NetworkManager with ipversion: "IPv4"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetPublicIP", "params": {"ipversion": "IPv4"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error `Service is not active` / `ERROR_UNAVAILABLE` / `The service is in an illegal state!!!.` |

---

<a id="networkmanager_ping_error"></a>
### TestCase Name
NetworkManager_Ping_Error

### TestCase ID
NM_86

### TestCase Objective
Check if the Ping method returns an error when the plugin is in a deactivated state

### TestCase Pre-condition

#### TestCase Pre-condition 1: Deactivate_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Deactivate plugin | *(Conditional statement executed only if previous step condition is met)*<br>Deactivate NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is deactivated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if previous step condition is met)*<br>Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check ping API response | Invoke Ping on org.rdk.NetworkManager with endpoint: "<PING_IP>", ipversion: "IPv4", count: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.Ping", "params": {"endpoint": "<PING_IP>", "ipversion": "IPv4", "count": 10}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error `Service is not active` / `ERROR_UNAVAILABLE` / `The service is in an illegal state!!!.` |

---

<a id="networkmanager_trace_error"></a>
### TestCase Name
NetworkManager_Trace_Error

### TestCase ID
NM_87

### TestCase Objective
Check if the Trace method returns an error when the plugin is in a deactivated state

### TestCase Pre-condition

#### TestCase Pre-condition 1: Deactivate_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Deactivate plugin | *(Conditional statement executed only if previous step condition is met)*<br>Deactivate NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is deactivated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if previous step condition is met)*<br>Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check trace API response | Invoke Trace on org.rdk.NetworkManager with endpoint: "<TRACE_IP>", ipversion: "IPv4", count: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.Trace", "params": {"endpoint": "<TRACE_IP>", "ipversion": "IPv4", "count": 10}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error `Service is not active` / `ERROR_UNAVAILABLE` / `The service is in an illegal state!!!.` |

---

<a id="networkmanager_isconnectedtointernet_error"></a>
### TestCase Name
NetworkManager_IsConnectedToInternet_Error

### TestCase ID
NM_88

### TestCase Objective
Check if the IsConnectedToInternet method returns an error when the plugin is in a deactivated state

### TestCase Pre-condition

#### TestCase Pre-condition 1: Deactivate_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Deactivate plugin | *(Conditional statement executed only if previous step condition is met)*<br>Deactivate NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is deactivated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if previous step condition is met)*<br>Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check IsConnectedToInternet API response | Invoke IsConnectedToInternet on org.rdk.NetworkManager with ipversion: "IPv4"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.IsConnectedToInternet", "params": {"ipversion": "IPv4"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error `Service is not active` / `ERROR_UNAVAILABLE` / `The service is in an illegal state!!!.` |

---

<a id="networkmanager_getinterfacestate_error"></a>
### TestCase Name
NetworkManager_GetInterfaceState_Error

### TestCase ID
NM_89

### TestCase Objective
Check if the GetInterfaceState method returns an error when the plugin is in a deactivated state

### TestCase Pre-condition

#### TestCase Pre-condition 1: Deactivate_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Deactivate plugin | *(Conditional statement executed only if previous step condition is met)*<br>Deactivate NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is deactivated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if previous step condition is met)*<br>Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check GetInterfaceState API response | Invoke GetInterfaceState on org.rdk.NetworkManager with interface: "eth0"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.GetInterfaceState", "params": {"interface": "eth0"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error `Service is not active` / `ERROR_UNAVAILABLE` / `The service is in an illegal state!!!.` |

---

<a id="networkmanager_setinterfacestate_error"></a>
### TestCase Name
NetworkManager_SetInterfaceState_Error

### TestCase ID
NM_90

### TestCase Objective
Check if the SetInterfaceState method returns an error when the plugin is in a deactivated state

### TestCase Pre-condition

#### TestCase Pre-condition 1: Deactivate_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Deactivate plugin | *(Conditional statement executed only if previous step condition is met)*<br>Deactivate NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is deactivated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if previous step condition is met)*<br>Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check SetInterfaceState API response | Invoke SetInterfaceState on org.rdk.NetworkManager with interface: "eth0"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.SetInterfaceState", "params": {"interface": "eth0", "enabled": true}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error `Service is not active` / `ERROR_UNAVAILABLE` / `The service is in an illegal state!!!.` |

---

<a id="networkmanager_stopwifiscan_error"></a>
### TestCase Name
NetworkManager_StopWiFiScan_Error

### TestCase ID
NM_91

### TestCase Objective
Check if the StopWiFiScan method returns an error when the plugin is in a deactivated state

### TestCase Pre-condition

#### TestCase Pre-condition 1: Deactivate_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Deactivate plugin | *(Conditional statement executed only if previous step condition is met)*<br>Deactivate NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is deactivated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if previous step condition is met)*<br>Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check StopWiFiScan API response | Invoke StopWiFiScan on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.StopWiFiScan"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error `Service is not active` / `ERROR_UNAVAILABLE` / `The service is in an illegal state!!!.` |

---

<a id="networkmanager_wifidisconnect_error"></a>
### TestCase Name
NetworkManager_WiFiDisconnect_Error

### TestCase ID
NM_92

### TestCase Objective
Check if the WiFiDisconnect method returns an error when the plugin is in a deactivated state

### TestCase Pre-condition

#### TestCase Pre-condition 1: Deactivate_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Deactivate plugin | *(Conditional statement executed only if previous step condition is met)*<br>Deactivate NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.NetworkManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is deactivated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if previous step condition is met)*<br>Check active status of NetworkManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NetworkManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check WiFiDisconnect API response | Invoke WiFiDisconnect on org.rdk.NetworkManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.WiFiDisconnect"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error `Service is not active` / `ERROR_UNAVAILABLE` / `The service is in an illegal state!!!.` |



## Plugin Post-conditions


### Plugin Post-condition 1: Unregister_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unsubscribe from the onInterfaceStateChange event | Unregister the WebSocket event listener for `onInterfaceStateChange` to stop receiving `onInterfaceStateChange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.unregister", "params": {"event": "onInterfaceStateChange", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 2 | Unsubscribe from the onAvailableSSIDs event | Unregister the WebSocket event listener for `onAvailableSSIDs` to stop receiving `onAvailableSSIDs` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.unregister", "params": {"event": "onAvailableSSIDs", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 3 | Unsubscribe from the onWiFiStateChange event | Unregister the WebSocket event listener for `onWiFiStateChange` to stop receiving `onWiFiStateChange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NetworkManager.1.unregister", "params": {"event": "onWiFiStateChange", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 4 | Unsubscribe from the statechange event | Unregister the WebSocket event listener for `statechange` to stop receiving `statechange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.unregister", "params": {"event": "statechange", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |


## Test Attributes

**Supported Models** : IPSTB, RPI-Client

**Estimated duration** : 20 mins

**Priority** : High

**Release Version** : M133

<div align="right"><a href="#testscript-name">Go to Top</a></div>
