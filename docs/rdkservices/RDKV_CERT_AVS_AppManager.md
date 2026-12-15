## TestScript Name
RDKV_CERT_AVS_AppManager

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [AppManager_Get_Installed_Apps](#appmanager_get_installed_apps)
   - [AppManager_IsInstalled_Valid_AppId](#appmanager_isinstalled_valid_appid)
   - [AppManager_IsInstalled_With_Invalid_AppId](#appmanager_isinstalled_with_invalid_appid)
   - [AppManager_IsInstalled_Empty_AppId](#appmanager_isinstalled_empty_appid)
   - [AppManager_IsInstalled_NonExistent_AppId](#appmanager_isinstalled_nonexistent_appid)
   - [AppManager_IsInstalled_Numeric_AppId](#appmanager_isinstalled_numeric_appid)
   - [AppManager_IsInstalled_SpecialChar_AppId](#appmanager_isinstalled_specialchar_appid)
   - [AppManager_IsInstalled_Long_AppId](#appmanager_isinstalled_long_appid)
   - [AppManager_IsInstalled_With_Whitespace_AppId](#appmanager_isinstalled_with_whitespace_appid)
   - [AppManager_IsInstalled_Mixed_Alphanumeric_SpecialChars](#appmanager_isinstalled_mixed_alphanumeric_specialchars)
   - [AppManager_Get_Loaded_Apps](#appmanager_get_loaded_apps)
   - [AppManager_LaunchApp_Valid_Param](#appmanager_launchapp_valid_param)
   - [AppManager_LaunchApp_Invalid_AppId](#appmanager_launchapp_invalid_appid)
   - [AppManager_LaunchApp_Invalid_Intent](#appmanager_launchapp_invalid_intent)
   - [AppManager_LaunchApp_Invalid_LaunchArgs](#appmanager_launchapp_invalid_launchargs)
   - [AppManager_LaunchApp_Invalid_Params](#appmanager_launchapp_invalid_params)
   - [AppManager_LaunchApp_Empty_AppId](#appmanager_launchapp_empty_appid)
   - [AppManager_LaunchApp_Fail_Gracefully_Empty_Intent](#appmanager_launchapp_fail_gracefully_empty_intent)
   - [AppManager_LaunchApp_Fail_Gracefully_Empty_LaunchArgs](#appmanager_launchapp_fail_gracefully_empty_launchargs)
   - [AppManager_LaunchApp_Fail_Gracefully_Without_Params](#appmanager_launchapp_fail_gracefully_without_params)
   - [AppManager_LaunchApp_EdgeCase_LongStrings](#appmanager_launchapp_edgecase_longstrings)
   - [AppManager_PreloadApp_Valid_Param](#appmanager_preloadapp_valid_param)
   - [AppManager_PreloadApp_Empty_AppId](#appmanager_preloadapp_empty_appid)
   - [AppManager_PreloadApp_Empty_LaunchArgs](#appmanager_preloadapp_empty_launchargs)
   - [AppManager_PreloadApp_Special_Char_AppId](#appmanager_preloadapp_special_char_appid)
   - [AppManager_PreloadApp_Special_Char_LaunchArgs](#appmanager_preloadapp_special_char_launchargs)
   - [AppManager_PreloadApp_with_Numeric_AppId](#appmanager_preloadapp_with_numeric_appid)
   - [AppManager_PreloadApp_Numeric_LaunchArgs](#appmanager_preloadapp_numeric_launchargs)
   - [AppManager_PreloadApp_with_Alphanumeric_AppId](#appmanager_preloadapp_with_alphanumeric_appid)
   - [AppManager_PreloadApp_with_Alphanumeric_LaunchArgs](#appmanager_preloadapp_with_alphanumeric_launchargs)
   - [AppManager_PreloadApp_Valid_AppId_Already_Preloaded](#appmanager_preloadapp_valid_appid_already_preloaded)
   - [AppManager_CloseApp_Valid_AppId](#appmanager_closeapp_valid_appid)
   - [AppManager_CloseApp_Invalid_AppId](#appmanager_closeapp_invalid_appid)
   - [AppManager_CloseApp_Empty_AppId](#appmanager_closeapp_empty_appid)
   - [AppManager_CloseApp_Special_Char_AppId](#appmanager_closeapp_special_char_appid)
   - [AppManager_CloseApp_ValidAppId_NotLoaded](#appmanager_closeapp_validappid_notloaded)
   - [AppManager_TerminateApp_Valid_AppId_Param](#appmanager_terminateapp_valid_appid_param)
   - [AppManager_TerminateApp_Invalid_AppId](#appmanager_terminateapp_invalid_appid)
   - [AppManager_TerminateApp_Empty_AppId](#appmanager_terminateapp_empty_appid)
   - [AppManager_TerminateApp_Numeric_AppId](#appmanager_terminateapp_numeric_appid)
   - [AppManager_TerminateApp_Special_Char_AppId](#appmanager_terminateapp_special_char_appid)
   - [AppManager_StartSystemApp_Valid_AppId](#appmanager_startsystemapp_valid_appid)
   - [AppManager_StartSystemApp_Invalid_AppId](#appmanager_startsystemapp_invalid_appid)
   - [AppManager_StartSystemApp_Empty_AppId](#appmanager_startsystemapp_empty_appid)
   - [AppManager_StartSystemApp_Special_Char_AppId](#appmanager_startsystemapp_special_char_appid)
   - [AppManager_StartSystemApp_Numeric_AppId](#appmanager_startsystemapp_numeric_appid)
   - [AppManager_StopSystemApp_Valid_AppId](#appmanager_stopsystemapp_valid_appid)
   - [AppManager_StopSystemApp_Valid_AppId_Already_Stopped](#appmanager_stopsystemapp_valid_appid_already_stopped)
   - [AppManager_StopSystemApp_Invalid_AppId](#appmanager_stopsystemapp_invalid_appid)
   - [AppManager_StopSystemApp_Empty_AppId](#appmanager_stopsystemapp_empty_appid)
   - [AppManager_StopSystemApp_Special_Char_AppId](#appmanager_stopsystemapp_special_char_appid)
   - [AppManager_StopSystemApp_Numeric_AppId](#appmanager_stopsystemapp_numeric_appid)
   - [AppManager_StopSystemApp_Alphanumeric_AppId](#appmanager_stopsystemapp_alphanumeric_appid)
   - [AppManager_KillApp_Valid_AppId](#appmanager_killapp_valid_appid)
   - [AppManager_KillApp_Invalid_AppId](#appmanager_killapp_invalid_appid)
   - [AppManager_KillApp_Empty_AppId](#appmanager_killapp_empty_appid)
   - [AppManager_KillApp_Numeric_AppId](#appmanager_killapp_numeric_appid)
   - [AppManager_KillApp_Special_Char_AppId](#appmanager_killapp_special_char_appid)
   - [AppManager_Send_Intent_Valid_Params](#appmanager_send_intent_valid_params)
   - [AppManager_SendIntent_ValidAppId_EmptyIntent](#appmanager_sendintent_validappid_emptyintent)
   - [AppManager_SendIntent_EmptyAppId_ValidIntent](#appmanager_sendintent_emptyappid_validintent)
   - [AppManager_SendIntent_Empty_Params](#appmanager_sendintent_empty_params)
   - [AppManager_SendIntent_Invalid_AppId](#appmanager_sendintent_invalid_appid)
   - [AppManager_Clear_App_Data_Valid_AppId](#appmanager_clear_app_data_valid_appid)
   - [AppManager_Clear_App_Data_Invalid_AppId](#appmanager_clear_app_data_invalid_appid)
   - [AppManager_ClearAppData_Empty_AppId](#appmanager_clearappdata_empty_appid)
   - [AppManager_ClearAppData_SpecialCharacters](#appmanager_clearappdata_specialcharacters)
   - [AppManager_ClearAppData_Long_AppId](#appmanager_clearappdata_long_appid)
   - [AppManager_ClearAppData_Numeric_AppId](#appmanager_clearappdata_numeric_appid)
   - [AppManager_ClearAppData_Alphanumeric_AppId](#appmanager_clearappdata_alphanumeric_appid)
   - [AppManager_Clear_All_App_Data](#appmanager_clear_all_app_data)
   - [AppManager_SetAppProperty_ValidAppId_With_Delay](#appmanager_setappproperty_validappid_with_delay)
   - [AppManager_SetAppProperty_Empty_AppId_Key_Value](#appmanager_setappproperty_empty_appid_key_value)
   - [AppManager_SetAppProperty_Numeric_AppId_Key_Value](#appmanager_setappproperty_numeric_appid_key_value)
   - [AppManager_SetAppProperty_SpecialChars_All_Params](#appmanager_setappproperty_specialchars_all_params)
   - [AppManager_SetAppProperty_InvalidAppId_ValidKey_ValidValue](#appmanager_setappproperty_invalidappid_validkey_validvalue)
   - [AppManager_SetAppProperty_ValidAppId_InvalidKey_ValidValue](#appmanager_setappproperty_validappid_invalidkey_validvalue)
   - [AppManager_SetAppProperty_ValidAppId_EmptyKey_ValidValue](#appmanager_setappproperty_validappid_emptykey_validvalue)
   - [AppManager_GetAppProperty_ValidAppId_InvalidKey](#appmanager_getappproperty_validappid_invalidkey)
   - [AppManager_GetAppProperty_ValidAppId_EmptyKey](#appmanager_getappproperty_validappid_emptykey)
   - [AppManager_GetAppProperty_Invalid_AppId_Valid_Key](#appmanager_getappproperty_invalid_appid_valid_key)
   - [AppManager_GetAppProperty_Invalid_Params](#appmanager_getappproperty_invalid_params)
   - [AppManager_GetAppProperty_InvalidAppId_EmptyKey](#appmanager_getappproperty_invalidappid_emptykey)
   - [AppManager_GetAppProperty_EmptyAppId_ValidKey](#appmanager_getappproperty_emptyappid_validkey)
   - [AppManager_GetAppProperty_EmptyAppId_InvalidKey](#appmanager_getappproperty_emptyappid_invalidkey)
   - [AppManager_GetAppProperty_EmptyAppId_EmptyKey](#appmanager_getappproperty_emptyappid_emptykey)
   - [AppManager_Max_Running_Apps](#appmanager_max_running_apps)
   - [AppManager_GetAppProperty_ValidAppId_ValidKey_Pinlock](#appmanager_getappproperty_validappid_validkey_pinlock)
   - [AppManager_GetAppProperty_ValidAppId_ValidKey_InactivePriority](#appmanager_getappproperty_validappid_validkey_inactivepriority)
   - [AppManager_GetAppProperty_NumericAppId_NumericKey](#appmanager_getappproperty_numericappid_numerickey)
   - [AppManager_ActivateSystemApp_Valid_AppId](#appmanager_activatesystemapp_valid_appid)
   - [AppManager_ActivateSystemApp_Invalid_AppId](#appmanager_activatesystemapp_invalid_appid)
   - [AppManager_ActivateSystemApp_Empty_AppId](#appmanager_activatesystemapp_empty_appid)
   - [AppManager_ActivateSystemApp_Special_Char_AppId](#appmanager_activatesystemapp_special_char_appid)
   - [AppManager_ActivateSystemApp_Numeric_AppId](#appmanager_activatesystemapp_numeric_appid)
   - [AppManager_ActivateSystemApp_Without_Param](#appmanager_activatesystemapp_without_param)
   - [AppManager_DeactivateSystemApp_Valid_AppId](#appmanager_deactivatesystemapp_valid_appid)
   - [AppManager_DeactivateSystemApp_Invalid_AppId](#appmanager_deactivatesystemapp_invalid_appid)
   - [AppManager_DeactivateSystemApp_Empty_AppId](#appmanager_deactivatesystemapp_empty_appid)
   - [AppManager_DeactivateSystemApp_Special_Char_AppId](#appmanager_deactivatesystemapp_special_char_appid)
   - [AppManager_DeactivateSystemApp_Numeric_AppId](#appmanager_deactivatesystemapp_numeric_appid)
   - [AppManager_DeactivateSystemApp_Without_Param](#appmanager_deactivatesystemapp_without_param)
   - [AppManager_HibernateSystemApp_Valid_AppId](#appmanager_hibernatesystemapp_valid_appid)
   - [AppManager_HibernateSystemApp_Invalid_AppId](#appmanager_hibernatesystemapp_invalid_appid)
   - [AppManager_HibernateSystemApp_Empty_AppId](#appmanager_hibernatesystemapp_empty_appid)
   - [AppManager_HibernateSystemApp_Special_Char_AppId](#appmanager_hibernatesystemapp_special_char_appid)
   - [AppManager_HibernateSystemApp_Numeric_AppId](#appmanager_hibernatesystemapp_numeric_appid)
   - [AppManager_HibernateSystemApp_Without_Param](#appmanager_hibernatesystemapp_without_param)
   - [AppManager_Max_Inactive_Ramusage](#appmanager_max_inactive_ramusage)
   - [AppManager_On_AppLifecycleStateChanged_Event_After_Close](#appmanager_on_applifecyclestatechanged_event_after_close)
   - [AppManager_On_AppLifecycleStateChanged_Event_After_Kill](#appmanager_on_applifecyclestatechanged_event_after_kill)
   - [AppManager_On_AppLifecycleStateChanged_Event_After_Terminate](#appmanager_on_applifecyclestatechanged_event_after_terminate)
   - [AppManager_App_Launch_Twice](#appmanager_app_launch_twice)
   - [AppManager_Get_Loaded_Apps_After_Launch](#appmanager_get_loaded_apps_after_launch)
   - [AppManager_Get_Loaded_Apps_After_Close](#appmanager_get_loaded_apps_after_close)
   - [AppManager_Get_Loaded_Apps_After_Kill](#appmanager_get_loaded_apps_after_kill)
   - [AppManager_Get_Loaded_Apps_After_Terminate](#appmanager_get_loaded_apps_after_terminate)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **AppManager** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.AppManager` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_AppStorageManager_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of AppStorageManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AppStorageManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate AppStorageManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.AppStorageManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check active status of AppStorageManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AppStorageManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 2: Activate_DownloadManager_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of DownloadManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.DownloadManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate DownloadManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.DownloadManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check active status of DownloadManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.DownloadManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 3: Activate_AppPackageManager_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of AppPackageManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AppPackageManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate AppPackageManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.AppPackageManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check active status of AppPackageManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AppPackageManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 4: Activate_AppManager_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of AppManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AppManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate AppManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.AppManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check active status of AppManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AppManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 5: Check_Existing_Package_Before_Install

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check existing package | Get packages from AppPackageManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppPackageManager.1.listPackages"}' http://127.0.0.1:9998/jsonrpc` | Verify that the package list is returned successfully |
| 2 | Uninstall existing package | *(Conditional statement executed only if package/app is currently present)*<br>Uninstall on AppPackageManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppPackageManager.1.uninstall", "params": {"packageId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 3 | Download valid parameters | Download on DownloadManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DownloadManager.1.download", "params": {"url": "<PACKAGEMANAGER_APPLICATION_HOSTEDURL>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that a valid downloadId is returned |
| 4 | Install package on device | Install on AppPackageManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppPackageManager.1.install", "params": {"packageId": "<PACKAGEMANAGER_APPLICATION_NAME>", "version": "<PACKAGEMANAGER_APPLICATION_VERSION>", "fileLocator": "<result_step_4>", "name": "<PACKAGEMANAGER_ADDITIONALMETADATA_NAME>", "value": "<PACKAGEMANAGER_ADDITIONALMETADATA_VALUE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 5 | Verify installed package | Get packages from AppPackageManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppPackageManager.1.listPackages"}' http://127.0.0.1:9998/jsonrpc` | Confirm that the installed package is present in the package list |

### Plugin Pre-condition 6: Register_And_Listen_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Subscribe to the onAppLifecycleStateChanged event | Register a WebSocket event listener for `onAppLifecycleStateChanged` to receive `onAppLifecycleStateChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.register", "params": {"event": "onAppLifecycleStateChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |

### Plugin Pre-condition 7: Configure_Device_Parameter

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Configure packagemanager application name | `PACKAGEMANAGER_APPLICATION_NAME` must be set to the application/package name to be installed | The `PACKAGEMANAGER_APPLICATION_NAME` value should be correctly configured in the device-specific config file |
| 2 | Configure packagemanager application version | `PACKAGEMANAGER_APPLICATION_VERSION` must be set to the application version to be installed | The `PACKAGEMANAGER_APPLICATION_VERSION` value should be correctly configured in the device-specific config file |
| 3 | Configure packagemanager application hosted URL | `PACKAGEMANAGER_APPLICATION_HOSTEDURL` must be set to the hosted URL of the primary application/package | The `PACKAGEMANAGER_APPLICATION_HOSTEDURL` value should be correctly configured in the device-specific config file |
| 4 | Configure packagemanager additionalmetadata name | `PACKAGEMANAGER_ADDITIONALMETADATA_NAME` must be set to the additional metadata key associated with the application/package | The `PACKAGEMANAGER_ADDITIONALMETADATA_NAME` value should be correctly configured in the device-specific config file |
| 5 | Configure packagemanager additionalmetadata value | `PACKAGEMANAGER_ADDITIONALMETADATA_VALUE` must be set to the additional metadata value associated with the application/package | The `PACKAGEMANAGER_ADDITIONALMETADATA_VALUE` value should be correctly configured in the device-specific config file |
| 6 | Configure packagemanager application MD5 checksum value | `PACKAGEMANAGER_APPLICATION_MD5SUM_VALUE` must be set to the expected MD5 checksum of the application package for download integrity verification | The `PACKAGEMANAGER_APPLICATION_MD5SUM_VALUE` value should be correctly configured in the device-specific config file |
| 7 | Configure packagemanager system application name | `PACKAGEMANAGER_SYSTEM_APPLICATION_NAME` must be set to the name of the pre-installed system application used for validation | The `PACKAGEMANAGER_SYSTEM_APPLICATION_NAME` value should be correctly configured in the device-specific config file |
## Test Cases

<a id="appmanager_get_installed_apps"></a>
### TestCase Name
AppManager_Get_Installed_Apps

### TestCase ID
AM_01

### TestCase Objective
Check the response when applications are installed

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get installed apps | Invoke getInstalledApps on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getInstalledApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that installed applications appear in the list |

---

<a id="appmanager_isinstalled_valid_appid"></a>
### TestCase Name
AppManager_IsInstalled_Valid_AppId

### TestCase ID
AM_02

### TestCase Objective
Verify isInstalled with a valid appId of an installed application

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check whether app is installed | Invoke isInstalled on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.isInstalled", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Installed status matches expected value `true` |

---

<a id="appmanager_isinstalled_with_invalid_appid"></a>
### TestCase Name
AppManager_IsInstalled_With_Invalid_AppId

### TestCase ID
AM_03

### TestCase Objective
Verify isInstalled with an invalid appId of an application that is not installed

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Verify IsInstalled with invalid AppId | Invoke isInstalled on org.rdk.AppManager with appId: "InvalidAppId"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.isInstalled", "params": {"appId": "InvalidAppId"}}' http://127.0.0.1:9998/jsonrpc` | Installed status matches expected value `false` |

---

<a id="appmanager_isinstalled_empty_appid"></a>
### TestCase Name
AppManager_IsInstalled_Empty_AppId

### TestCase ID
AM_04

### TestCase Objective
Verify isInstalled with an empty string as appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Verify IsInstalled empty AppId | Invoke isInstalled on org.rdk.AppManager with appId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.isInstalled", "params": {"appId": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_isinstalled_nonexistent_appid"></a>
### TestCase Name
AppManager_IsInstalled_NonExistent_AppId

### TestCase ID
AM_05

### TestCase Objective
Verify isInstalled with a non-existent appId (e.g., random string)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Verify IsInstalled NonExistent AppId | Invoke isInstalled on org.rdk.AppManager with appId: "zxcvbasdfg"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.isInstalled", "params": {"appId": "zxcvbasdfg"}}' http://127.0.0.1:9998/jsonrpc` | Installed status matches expected value `false` |

---

<a id="appmanager_isinstalled_numeric_appid"></a>
### TestCase Name
AppManager_IsInstalled_Numeric_AppId

### TestCase ID
AM_06

### TestCase Objective
Verify isInstalled with a numeric value as appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Verify IsInstalled numeric AppId | Invoke isInstalled on org.rdk.AppManager with appId: 12345<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.isInstalled", "params": {"appId": 12345}}' http://127.0.0.1:9998/jsonrpc` | Installed status matches expected value `false` |

---

<a id="appmanager_isinstalled_specialchar_appid"></a>
### TestCase Name
AppManager_IsInstalled_SpecialChar_AppId

### TestCase ID
AM_07

### TestCase Objective
Verify isInstalled with a special character string as appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Verify IsInstalled SpecialChar AppId | Invoke isInstalled on org.rdk.AppManager with appId: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.isInstalled", "params": {"appId": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | Installed status matches expected value `false` |

---

<a id="appmanager_isinstalled_long_appid"></a>
### TestCase Name
AppManager_IsInstalled_Long_AppId

### TestCase ID
AM_08

### TestCase Objective
Verify isInstalled with a very long string as appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Verify IsInstalled long AppId | Invoke isInstalled on org.rdk.AppManager with appId: "VeryLongStringForAppIdTestingPurpose"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.isInstalled", "params": {"appId": "VeryLongStringForAppIdTestingPurpose"}}' http://127.0.0.1:9998/jsonrpc` | Installed status matches expected value `false` |

---

<a id="appmanager_isinstalled_with_whitespace_appid"></a>
### TestCase Name
AppManager_IsInstalled_With_Whitespace_AppId

### TestCase ID
AM_09

### TestCase Objective
Verify isInstalled with an appId containing spaces or whitespace characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Verify IsInstalled whitespace AppId | Invoke isInstalled on org.rdk.AppManager with appId: "App Id"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.isInstalled", "params": {"appId": "App Id"}}' http://127.0.0.1:9998/jsonrpc` | Installed status matches expected value `false` |

---

<a id="appmanager_isinstalled_mixed_alphanumeric_specialchars"></a>
### TestCase Name
AppManager_IsInstalled_Mixed_Alphanumeric_SpecialChars

### TestCase ID
AM_10

### TestCase Objective
Verify isInstalled with an appId containing mixed alphanumeric and special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check whether app is installed | Invoke isInstalled on org.rdk.AppManager with appId: "MixedAlphaNum@123!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.isInstalled", "params": {"appId": "MixedAlphaNum@123!"}}' http://127.0.0.1:9998/jsonrpc` | Installed status matches expected value `false` |

---

<a id="appmanager_get_loaded_apps"></a>
### TestCase Name
AppManager_Get_Loaded_Apps

### TestCase ID
AM_11

### TestCase Objective
Retrieves a list of applications currently loaded

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get loaded apps | Invoke getLoadedApps on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Ensure the getLoadedApps API responds without errors when no applications are running, and provides a non-empty response when applications are active |

---

<a id="appmanager_launchapp_valid_param"></a>
### TestCase Name
AppManager_LaunchApp_Valid_Param

### TestCase ID
AM_12

### TestCase Objective
Verify that the launchApp method successfully launches an application when provided with a valid appId

### TestCase Pre-condition

#### TestCase Pre-condition 1: Terminate_Existing_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check loaded apps | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 2 | Terminate app valid param | *(Conditional statement executed only if package/app is currently present)*<br>Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app valid param | Invoke launchApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 2 | Check app launched | Invoke getLoadedApps on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |

### TestCase Post-condition

#### TestCase Post-condition 1: Terminate_Application

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Terminate app valid param | Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_launchapp_invalid_appid"></a>
### TestCase Name
AppManager_LaunchApp_Invalid_AppId

### TestCase ID
AM_13

### TestCase Objective
Verify that the launchApp method fails gracefully when an invalid appId is provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app invalid AppId | Invoke launchApp on org.rdk.AppManager with appId: "InvalidAppId"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "InvalidAppId"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_launchapp_invalid_intent"></a>
### TestCase Name
AppManager_LaunchApp_Invalid_Intent

### TestCase ID
AM_14

### TestCase Objective
Verify that the launchApp method fails gracefully when an invalid intent is provided, while appId is valid

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app invalid intent | Invoke launchApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", intent: "InvalidIntent"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "intent": "InvalidIntent"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_launchapp_invalid_launchargs"></a>
### TestCase Name
AppManager_LaunchApp_Invalid_LaunchArgs

### TestCase ID
AM_15

### TestCase Objective
Verify that the launchApp method fails gracefully when an invalid launchArgs is provided, while appId is valid

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app invalid LaunchArgs | Invoke launchApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", launchArgs: "InvalidSource"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "launchArgs": "InvalidSource"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_launchapp_invalid_params"></a>
### TestCase Name
AppManager_LaunchApp_Invalid_Params

### TestCase ID
AM_16

### TestCase Objective
Verify that the launchApp method fails gracefully when all parameters appId, intent, and launchArgs are invalid

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app invalid params | Invoke launchApp on org.rdk.AppManager with appId: "InvalidAppId", intent: "InvalidIntent", launchArgs: "InvalidSource"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "InvalidAppId", "intent": "InvalidIntent", "launchArgs": "InvalidSource"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_launchapp_empty_appid"></a>
### TestCase Name
AppManager_LaunchApp_Empty_AppId

### TestCase ID
AM_17

### TestCase Objective
Verify that the launchApp method fails gracefully when the appId parameter is empty

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app empty AppId | Invoke launchApp on org.rdk.AppManager with appId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_launchapp_fail_gracefully_empty_intent"></a>
### TestCase Name
AppManager_LaunchApp_Fail_Gracefully_Empty_Intent

### TestCase ID
AM_18

### TestCase Objective
Verify that the launchApp method fails gracefully when the intent parameter is empty, while appId is provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app empty intent | Invoke launchApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", intent: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "intent": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_launchapp_fail_gracefully_empty_launchargs"></a>
### TestCase Name
AppManager_LaunchApp_Fail_Gracefully_Empty_LaunchArgs

### TestCase ID
AM_19

### TestCase Objective
Verify that the launchApp method fails gracefully when the launchArgs parameter is empty, while appId is provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app empty LaunchArgs | Invoke launchApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", launchArgs: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "launchArgs": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_launchapp_fail_gracefully_without_params"></a>
### TestCase Name
AppManager_LaunchApp_Fail_Gracefully_Without_Params

### TestCase ID
AM_20

### TestCase Objective
Verify that the launchApp method fails gracefully when all parameters appId, intent, and launchArgs are missing

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app without params | Invoke launchApp on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_launchapp_edgecase_longstrings"></a>
### TestCase Name
AppManager_LaunchApp_EdgeCase_LongStrings

### TestCase ID
AM_21

### TestCase Objective
Verify that the launchApp method handles edge cases, such as extremely long strings for appId, intent, and launchArgs, without crashing or unexpected behavior

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app long strings | Invoke launchApp on org.rdk.AppManager with appId: "A_very_long_string_exceeding_normal_limits_for_testing_purposes_appId", intent: "A_very_long_string_exceeding_normal_limits_for_testing_purposes_intent", launchArgs: "A_very_long_string_exceeding_normal_limits_for_testing_purposes_source"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "A_very_long_string_exceeding_normal_limits_for_testing_purposes_appId", "intent": "A_very_long_string_exceeding_normal_limits_for_testing_purposes_intent", "launchArgs": "A_very_long_string_exceeding_normal_limits_for_testing_purposes_source"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_preloadapp_valid_param"></a>
### TestCase Name
AppManager_PreloadApp_Valid_Param

### TestCase ID
AM_22

### TestCase Objective
Verify preloadApp with a valid param when provided with a valid appId

### TestCase Pre-condition

#### TestCase Pre-condition 1: Terminate_Existing_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check loaded apps | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 2 | Terminate app valid param | *(Conditional statement executed only if package/app is currently present)*<br>Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | PreloadApp valid param | Invoke preloadApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.preloadApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 2 | Check app launched | Invoke getLoadedApps on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |

### TestCase Post-condition

#### TestCase Post-condition 1: Terminate_Application

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Terminate app valid param | Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_preloadapp_empty_appid"></a>
### TestCase Name
AppManager_PreloadApp_Empty_AppId

### TestCase ID
AM_23

### TestCase Objective
Verify preloadApp with an empty string as appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | PreloadApp empty AppId | Invoke preloadApp on org.rdk.AppManager with appId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.preloadApp", "params": {"appId": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_preloadapp_empty_launchargs"></a>
### TestCase Name
AppManager_PreloadApp_Empty_LaunchArgs

### TestCase ID
AM_24

### TestCase Objective
Verify preloadApp with an empty string as launchArgs

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | PreloadApp empty LaunchArgs | Invoke preloadApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", launchArgs: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.preloadApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "launchArgs": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_preloadapp_special_char_appid"></a>
### TestCase Name
AppManager_PreloadApp_Special_Char_AppId

### TestCase ID
AM_25

### TestCase Objective
Verify preloadApp with an appId containing special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Preload app special char AppId | Invoke preloadApp on org.rdk.AppManager with appId: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.preloadApp", "params": {"appId": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_preloadapp_special_char_launchargs"></a>
### TestCase Name
AppManager_PreloadApp_Special_Char_LaunchArgs

### TestCase ID
AM_26

### TestCase Objective
Verify preloadApp with launchArgs containing special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | PreloadApp special char LaunchArgs | Invoke preloadApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", launchArgs: "()*^!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.preloadApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "launchArgs": "()*^!"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_preloadapp_with_numeric_appid"></a>
### TestCase Name
AppManager_PreloadApp_with_Numeric_AppId

### TestCase ID
AM_27

### TestCase Objective
Verify preloadApp with an appId containing only numeric characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | PreloadApp with numeric AppId | Invoke preloadApp on org.rdk.AppManager with appId: 123456<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.preloadApp", "params": {"appId": 123456}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_preloadapp_numeric_launchargs"></a>
### TestCase Name
AppManager_PreloadApp_Numeric_LaunchArgs

### TestCase ID
AM_28

### TestCase Objective
Verify preloadApp with launchArgs containing only numeric characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Preload app numeric LaunchArgs | Invoke preloadApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", launchArgs: 123456<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.preloadApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "launchArgs": 123456}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_preloadapp_with_alphanumeric_appid"></a>
### TestCase Name
AppManager_PreloadApp_with_Alphanumeric_AppId

### TestCase ID
AM_29

### TestCase Objective
Verify preloadApp with an appId containing a mix of alphanumeric characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | PreloadApp with alphanumeric AppId | Invoke preloadApp on org.rdk.AppManager with appId: "abc123XYZ"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.preloadApp", "params": {"appId": "abc123XYZ"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message`ERROR_GENERAL` |

---

<a id="appmanager_preloadapp_with_alphanumeric_launchargs"></a>
### TestCase Name
AppManager_PreloadApp_with_Alphanumeric_LaunchArgs

### TestCase ID
AM_30

### TestCase Objective
Verify preloadApp with launchArgs containing a mix of alphanumeric characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | PreloadApp with alphanumeric LaunchArgs | Invoke preloadApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", launchArgs: "arg1Value2Test3"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.preloadApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "launchArgs": "arg1Value2Test3"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_preloadapp_valid_appid_already_preloaded"></a>
### TestCase Name
AppManager_PreloadApp_Valid_AppId_Already_Preloaded

### TestCase ID
AM_31

### TestCase Objective
Verify preloadApp with an appId that is a valid application but is already preloaded

### TestCase Pre-condition

#### TestCase Pre-condition 1: Terminate_Existing_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check loaded apps | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 2 | Terminate app valid param | *(Conditional statement executed only if package/app is currently present)*<br>Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | PreloadApp valid AppId | Invoke preloadApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.preloadApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 2 | Check app launched | Invoke getLoadedApps on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 3 | PreloadApp valid AppId already preloaded | Invoke preloadApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.preloadApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

### TestCase Post-condition

#### TestCase Post-condition 1: Terminate_Application

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Terminate app valid param | Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_closeapp_valid_appid"></a>
### TestCase Name
AppManager_CloseApp_Valid_AppId

### TestCase ID
AM_32

### TestCase Objective
Verify closeApp with valid appId

### TestCase Pre-condition

#### TestCase Pre-condition 1: Terminate_Existing_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check loaded apps | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 2 | Terminate app valid param | *(Conditional statement executed only if package/app is currently present)*<br>Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 3 | Launch app valid params | Launch App on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 4 | Check app launched | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Close app valid params | Invoke closeApp on org.rdk.LifecycleManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.LifecycleManager.1.closeApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### TestCase Post-condition

#### TestCase Post-condition 1: Terminate_Application

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Terminate app valid param | Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_closeapp_invalid_appid"></a>
### TestCase Name
AppManager_CloseApp_Invalid_AppId

### TestCase ID
AM_33

### TestCase Objective
Verify closeApp with an invalid appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Close app invalid AppId | Invoke closeApp on org.rdk.LifecycleManager with appId: "InvalidAppId"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.LifecycleManager.1.closeApp", "params": {"appId": "InvalidAppId"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_closeapp_empty_appid"></a>
### TestCase Name
AppManager_CloseApp_Empty_AppId

### TestCase ID
AM_34

### TestCase Objective
Verify closeApp with an empty appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Close app empty AppId | Invoke closeApp on org.rdk.LifecycleManager with appId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.LifecycleManager.1.closeApp", "params": {"appId": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_closeapp_special_char_appid"></a>
### TestCase Name
AppManager_CloseApp_Special_Char_AppId

### TestCase ID
AM_35

### TestCase Objective
Verify closeApp with an appId containing special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Close app special char AppId | Invoke closeApp on org.rdk.LifecycleManager with appId: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.LifecycleManager.1.closeApp", "params": {"appId": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_closeapp_validappid_notloaded"></a>
### TestCase Name
AppManager_CloseApp_ValidAppId_NotLoaded

### TestCase ID
AM_36

### TestCase Objective
Verify closeApp with an appId that is valid but the app is not loaded in the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Close app valid NotLoaded | Invoke closeApp on org.rdk.LifecycleManager with appId: "Cobalt"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.LifecycleManager.1.closeApp", "params": {"appId": "Cobalt"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_terminateapp_valid_appid_param"></a>
### TestCase Name
AppManager_TerminateApp_Valid_AppId_Param

### TestCase ID
AM_37

### TestCase Objective
Verify terminateApp with valid appId

### TestCase Pre-condition

#### TestCase Pre-condition 1: Terminate_Existing_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check loaded apps | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 2 | Terminate app valid param | *(Conditional statement executed only if package/app is currently present)*<br>Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 3 | Launch app valid params | Launch App on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 4 | Check app launched | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Terminate app valid param | Invoke terminateApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_terminateapp_invalid_appid"></a>
### TestCase Name
AppManager_TerminateApp_Invalid_AppId

### TestCase ID
AM_38

### TestCase Objective
Verify terminateApp with an invalid appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Terminate app invalid AppId | Invoke terminateApp on org.rdk.AppManager with appId: "InvalidAppId"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "InvalidAppId"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_terminateapp_empty_appid"></a>
### TestCase Name
AppManager_TerminateApp_Empty_AppId

### TestCase ID
AM_39

### TestCase Objective
Verify terminateApp with an empty appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Terminate app empty AppId | Invoke terminateApp on org.rdk.AppManager with appId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_terminateapp_numeric_appid"></a>
### TestCase Name
AppManager_TerminateApp_Numeric_AppId

### TestCase ID
AM_40

### TestCase Objective
Verify terminateApp with an appId containing only numeric characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Terminate app numeric AppId | Invoke terminateApp on org.rdk.AppManager with appId: 12345<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": 12345}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_terminateapp_special_char_appid"></a>
### TestCase Name
AppManager_TerminateApp_Special_Char_AppId

### TestCase ID
AM_41

### TestCase Objective
Verify terminateApp with an appId containing special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Terminate app special char AppId | Invoke terminateApp on org.rdk.AppManager with appId: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_startsystemapp_valid_appid"></a>
### TestCase Name
AppManager_StartSystemApp_Valid_AppId

### TestCase ID
AM_42

### TestCase Objective
Verify startSystemApp with a valid appId of an installed device application

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start system app | Invoke startSystemApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.startSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_startsystemapp_invalid_appid"></a>
### TestCase Name
AppManager_StartSystemApp_Invalid_AppId

### TestCase ID
AM_43

### TestCase Objective
Verify startSystemApp with an invalid appId that does not exist in the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start system app invalid AppId | Invoke startSystemApp on org.rdk.AppManager with appId: "InvalidAppId"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.startSystemApp", "params": {"appId": "InvalidAppId"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_startsystemapp_empty_appid"></a>
### TestCase Name
AppManager_StartSystemApp_Empty_AppId

### TestCase ID
AM_44

### TestCase Objective
Verify startSystemApp with an empty string as appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start system app empty AppId | Invoke startSystemApp on org.rdk.AppManager with appId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.startSystemApp", "params": {"appId": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_startsystemapp_special_char_appid"></a>
### TestCase Name
AppManager_StartSystemApp_Special_Char_AppId

### TestCase ID
AM_45

### TestCase Objective
Verify startSystemApp with an appId containing special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start system app special char | Invoke startSystemApp on org.rdk.AppManager with appId: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.startSystemApp", "params": {"appId": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_startsystemapp_numeric_appid"></a>
### TestCase Name
AppManager_StartSystemApp_Numeric_AppId

### TestCase ID
AM_46

### TestCase Objective
Verify startSystemApp with an appId containing only numeric characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start system app numeric AppId | Invoke startSystemApp on org.rdk.AppManager with appId: 12345<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.startSystemApp", "params": {"appId": 12345}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_stopsystemapp_valid_appid"></a>
### TestCase Name
AppManager_StopSystemApp_Valid_AppId

### TestCase ID
AM_47

### TestCase Objective
Verify stopSystemApp with a valid appId of an actively running device application

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Stop system app | Invoke stopSystemApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.stopSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_stopsystemapp_valid_appid_already_stopped"></a>
### TestCase Name
AppManager_StopSystemApp_Valid_AppId_Already_Stopped

### TestCase ID
AM_48

### TestCase Objective
Verify stopSystemApp with a valid appId of a device application that is already stopped

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start system app | Invoke startSystemApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.startSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 2 | Stop system app | Invoke stopSystemApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.stopSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 3 | Stop system app | Invoke stopSystemApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.stopSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_stopsystemapp_invalid_appid"></a>
### TestCase Name
AppManager_StopSystemApp_Invalid_AppId

### TestCase ID
AM_49

### TestCase Objective
Verify stopSystemApp with an invalid appId that does not exist in the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Stop system app invalid AppId | Invoke stopSystemApp on org.rdk.AppManager with appId: "InvalidAppId"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.stopSystemApp", "params": {"appId": "InvalidAppId"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_stopsystemapp_empty_appid"></a>
### TestCase Name
AppManager_StopSystemApp_Empty_AppId

### TestCase ID
AM_50

### TestCase Objective
Verify stopSystemApp with an empty string as the appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Stop system app empty AppId | Invoke stopSystemApp on org.rdk.AppManager with appId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.stopSystemApp", "params": {"appId": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_stopsystemapp_special_char_appid"></a>
### TestCase Name
AppManager_StopSystemApp_Special_Char_AppId

### TestCase ID
AM_51

### TestCase Objective
Verify stopSystemApp with an appId containing special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Stop system app special char | Invoke stopSystemApp on org.rdk.AppManager with appId: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.stopSystemApp", "params": {"appId": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_stopsystemapp_numeric_appid"></a>
### TestCase Name
AppManager_StopSystemApp_Numeric_AppId

### TestCase ID
AM_52

### TestCase Objective
Verify stopSystemApp with an appId containing only numeric values

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Stop system app numeric AppId | Invoke stopSystemApp on org.rdk.AppManager with appId: 12345<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.stopSystemApp", "params": {"appId": 12345}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_stopsystemapp_alphanumeric_appid"></a>
### TestCase Name
AppManager_StopSystemApp_Alphanumeric_AppId

### TestCase ID
AM_53

### TestCase Objective
Verify stopSystemApp with an appId containing a mix of alphanumeric characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Stop system app alphanumeric AppId | Invoke stopSystemApp on org.rdk.AppManager with appId: "App123Alpha"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.stopSystemApp", "params": {"appId": "App123Alpha"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_killapp_valid_appid"></a>
### TestCase Name
AppManager_KillApp_Valid_AppId

### TestCase ID
AM_54

### TestCase Objective
Verify killApp with valid appId

### TestCase Pre-condition

#### TestCase Pre-condition 1: Terminate_Existing_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check loaded apps | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 2 | Terminate app valid param | *(Conditional statement executed only if package/app is currently present)*<br>Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 3 | Launch app valid params | Launch App on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 4 | Check app launched | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Kill app valid param | Invoke killApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.killApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_killapp_invalid_appid"></a>
### TestCase Name
AppManager_KillApp_Invalid_AppId

### TestCase ID
AM_55

### TestCase Objective
Verify killApp with an invalid appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Kill app invalid AppId | Invoke killApp on org.rdk.AppManager with appId: "InvalidApp"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.killApp", "params": {"appId": "InvalidApp"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_killapp_empty_appid"></a>
### TestCase Name
AppManager_KillApp_Empty_AppId

### TestCase ID
AM_56

### TestCase Objective
Verify killApp with an empty appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Kill app empty AppId | Invoke killApp on org.rdk.AppManager with appId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.killApp", "params": {"appId": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_killapp_numeric_appid"></a>
### TestCase Name
AppManager_KillApp_Numeric_AppId

### TestCase ID
AM_57

### TestCase Objective
Verify killApp with a numeric appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Kill app numeric AppId | Invoke killApp on org.rdk.AppManager with appId: 12345<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.killApp", "params": {"appId": 12345}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_killapp_special_char_appid"></a>
### TestCase Name
AppManager_KillApp_Special_Char_AppId

### TestCase ID
AM_58

### TestCase Objective
Verify killApp with an appId containing special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Kill app special char AppId | Invoke killApp on org.rdk.AppManager with appId: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.killApp", "params": {"appId": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_send_intent_valid_params"></a>
### TestCase Name
AppManager_Send_Intent_Valid_Params

### TestCase ID
AM_59

### TestCase Objective
Verify sendIntent with valid appId and valid intent

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send intent valid params | Invoke sendIntent on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", intent: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.sendIntent", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "intent": ""}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_sendintent_validappid_emptyintent"></a>
### TestCase Name
AppManager_SendIntent_ValidAppId_EmptyIntent

### TestCase ID
AM_60

### TestCase Objective
Verify sendIntent with valid appId and an empty string for intent

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send intent ValidAppId EmptyIntent | Invoke sendIntent on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", intent: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.sendIntent", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "intent": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_sendintent_emptyappid_validintent"></a>
### TestCase Name
AppManager_SendIntent_EmptyAppId_ValidIntent

### TestCase ID
AM_61

### TestCase Objective
Verify sendIntent with an empty string for appId and valid intent

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send intent empty AppId ValidIntent | Invoke sendIntent on org.rdk.AppManager with appId: "", intent: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.sendIntent", "params": {"appId": "", "intent": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_sendintent_empty_params"></a>
### TestCase Name
AppManager_SendIntent_Empty_Params

### TestCase ID
AM_62

### TestCase Objective
Verify sendIntent with empty strings for all parameters appId and intent

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send intent empty params | Invoke sendIntent on org.rdk.AppManager with appId: "", intent: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.sendIntent", "params": {"appId": "", "intent": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_sendintent_invalid_appid"></a>
### TestCase Name
AppManager_SendIntent_Invalid_AppId

### TestCase ID
AM_63

### TestCase Objective
Verify sendIntent with invalid appId and valid intent

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send intent invalid AppId | Invoke sendIntent on org.rdk.AppManager with appId: "InvalidAppId", intent: "start"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.sendIntent", "params": {"appId": "InvalidAppId", "intent": "start"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_clear_app_data_valid_appid"></a>
### TestCase Name
AppManager_Clear_App_Data_Valid_AppId

### TestCase ID
AM_64

### TestCase Objective
Verify clearAppData with a valid appId of an installed application

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Clear app data valid AppId | Invoke clear on org.rdk.AppStorageManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppStorageManager.1.clear", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_clear_app_data_invalid_appid"></a>
### TestCase Name
AppManager_Clear_App_Data_Invalid_AppId

### TestCase ID
AM_65

### TestCase Objective
Verify clearAppData with an invalid appId that does not exist in the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Clear app data invalid AppId | Invoke clear on org.rdk.AppStorageManager with appId: "InvalidAppId"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppStorageManager.1.clear", "params": {"appId": "InvalidAppId"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_clearappdata_empty_appid"></a>
### TestCase Name
AppManager_ClearAppData_Empty_AppId

### TestCase ID
AM_66

### TestCase Objective
Verify clearAppData with an empty string as appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Clear app data empty AppId | Invoke clear on org.rdk.AppStorageManager with appId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppStorageManager.1.clear", "params": {"appId": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_clearappdata_specialcharacters"></a>
### TestCase Name
AppManager_ClearAppData_SpecialCharacters

### TestCase ID
AM_67

### TestCase Objective
Verify clearAppData with appId containing special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Clear app data special characters | Invoke clear on org.rdk.AppStorageManager with appId: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppStorageManager.1.clear", "params": {"appId": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_clearappdata_long_appid"></a>
### TestCase Name
AppManager_ClearAppData_Long_AppId

### TestCase ID
AM_68

### TestCase Objective
Verify clearAppData with appId containing a very long string

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Clear app data long AppId | Invoke clear on org.rdk.AppStorageManager with appId: "A_very_long_string_characters_here"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppStorageManager.1.clear", "params": {"appId": "A_very_long_string_characters_here"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_clearappdata_numeric_appid"></a>
### TestCase Name
AppManager_ClearAppData_Numeric_AppId

### TestCase ID
AM_69

### TestCase Objective
Verify clearAppData with appId containing only numeric characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Clear app data numeric AppId | Invoke clear on org.rdk.AppStorageManager with appId: 12345<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppStorageManager.1.clear", "params": {"appId": 12345}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_clearappdata_alphanumeric_appid"></a>
### TestCase Name
AppManager_ClearAppData_Alphanumeric_AppId

### TestCase ID
AM_70

### TestCase Objective
Verify clearAppData with appId containing a mix of alphanumeric characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Clear app data alphanumeric AppId | Invoke clear on org.rdk.AppStorageManager with appId: "TestApp123"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppStorageManager.1.clear", "params": {"appId": "TestApp123"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_clear_all_app_data"></a>
### TestCase Name
AppManager_Clear_All_App_Data

### TestCase ID
AM_71

### TestCase Objective
Verify that clearAllAppData successfully clears all persistent data for all installed applications when invoked

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Clear all app data | Invoke clearAllAppData on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.clearAllAppData"}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_setappproperty_validappid_with_delay"></a>
### TestCase Name
AppManager_SetAppProperty_ValidAppId_With_Delay

### TestCase ID
AM_72

### TestCase Objective
Verify setAppProperty sets key 'delay' to value '10' for the valid appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set app property delay 10 | Invoke setAppProperty on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", key: "delay", value: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.setAppProperty", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "key": "delay", "value": 10}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 2 | Verify get app property | Invoke getAppProperty on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", key: "delay"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getAppProperty", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "key": "delay"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned status matches the expected value `10`  |

---

<a id="appmanager_setappproperty_empty_appid_key_value"></a>
### TestCase Name
AppManager_SetAppProperty_Empty_AppId_Key_Value

### TestCase ID
AM_73

### TestCase Objective
Verify setAppProperty with all parameters empty.

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set app property empty params | Invoke setAppProperty on org.rdk.AppManager with appId: "", key: "", value: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.setAppProperty", "params": {"appId": "", "key": "", "value": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_setappproperty_numeric_appid_key_value"></a>
### TestCase Name
AppManager_SetAppProperty_Numeric_AppId_Key_Value

### TestCase ID
AM_74

### TestCase Objective
Verify setAppProperty with numeric strings for all parameters.

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set app property numeric params | Invoke setAppProperty on org.rdk.AppManager with appId: 12345, key: 67890, value: 12345<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.setAppProperty", "params": {"appId": 12345, "key": 67890, "value": 12345}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_setappproperty_specialchars_all_params"></a>
### TestCase Name
AppManager_SetAppProperty_SpecialChars_All_Params

### TestCase ID
AM_75

### TestCase Objective
Verify setAppProperty with only special characters for all parameters.

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set app property special chars all | Invoke setAppProperty on org.rdk.AppManager with appId: "()^*!", key: "!*()", value: "@@@"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.setAppProperty", "params": {"appId": "()^*!", "key": "!*()", "value": "@@@"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_setappproperty_invalidappid_validkey_validvalue"></a>
### TestCase Name
AppManager_SetAppProperty_InvalidAppId_ValidKey_ValidValue

### TestCase ID
AM_76

### TestCase Objective
Verify setAppProperty with invalid appId and valid key/value.

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set app property invalid AppId | Invoke setAppProperty on org.rdk.AppManager with appId: "Invalid@AppId!", key: "delay", value: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.setAppProperty", "params": {"appId": "Invalid@AppId!", "key": "delay", "value": 10}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_setappproperty_validappid_invalidkey_validvalue"></a>
### TestCase Name
AppManager_SetAppProperty_ValidAppId_InvalidKey_ValidValue

### TestCase ID
AM_77

### TestCase Objective
Verify setAppProperty with valid appId, invalid key, valid value.

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set app property InvalidKey | Invoke setAppProperty on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", key: "Invalid#Key", value: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.setAppProperty", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "key": "Invalid#Key", "value": 10}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_setappproperty_validappid_emptykey_validvalue"></a>
### TestCase Name
AppManager_SetAppProperty_ValidAppId_EmptyKey_ValidValue

### TestCase ID
AM_78

### TestCase Objective
Verify setAppProperty with valid appId/value and empty key.

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set app property EmptyKey | Invoke setAppProperty on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", key: "", value: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.setAppProperty", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "key": "", "value": 10}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_getappproperty_validappid_invalidkey"></a>
### TestCase Name
AppManager_GetAppProperty_ValidAppId_InvalidKey

### TestCase ID
AM_79

### TestCase Objective
Verify getAppProperty with valid appId and invalid key

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get app property with invalid parameters (error case) | Invoke getAppProperty on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", key: "InvalidKey"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getAppProperty", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "key": "InvalidKey"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_getappproperty_validappid_emptykey"></a>
### TestCase Name
AppManager_GetAppProperty_ValidAppId_EmptyKey

### TestCase ID
AM_80

### TestCase Objective
Verify getAppProperty with valid appId and empty key

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get app property with invalid parameters (error case) | Invoke getAppProperty on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", key: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getAppProperty", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "key": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_getappproperty_invalid_appid_valid_key"></a>
### TestCase Name
AppManager_GetAppProperty_Invalid_AppId_Valid_Key

### TestCase ID
AM_81

### TestCase Objective
Verify getAppProperty with invalid appId and valid key

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Verify GetAppProperty invalid AppId valid key | Invoke getAppProperty on org.rdk.AppManager with appId: "InvalidAppId", key: "delay"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getAppProperty", "params": {"appId": "InvalidAppId", "key": "delay"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_getappproperty_invalid_params"></a>
### TestCase Name
AppManager_GetAppProperty_Invalid_Params

### TestCase ID
AM_82

### TestCase Objective
Verify getAppProperty with invalid appId and invalid key

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Verify GetAppProperty invalid params | Invoke getAppProperty on org.rdk.AppManager with appId: "InvalidAppId", key: "InvalidKey"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getAppProperty", "params": {"appId": "InvalidAppId", "key": "InvalidKey"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_getappproperty_invalidappid_emptykey"></a>
### TestCase Name
AppManager_GetAppProperty_InvalidAppId_EmptyKey

### TestCase ID
AM_83

### TestCase Objective
Verify getAppProperty with invalid appId and empty key.

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get app property invalid AppId EmptyKey | Invoke getAppProperty on org.rdk.AppManager with appId: "InvalidAppId", key: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getAppProperty", "params": {"appId": "InvalidAppId", "key": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_getappproperty_emptyappid_validkey"></a>
### TestCase Name
AppManager_GetAppProperty_EmptyAppId_ValidKey

### TestCase ID
AM_84

### TestCase Objective
Verify getAppProperty with empty appId and valid key

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get app property empty AppId ValidKey | Invoke getAppProperty on org.rdk.AppManager with appId: "", key: "delay"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getAppProperty", "params": {"appId": "", "key": "delay"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_getappproperty_emptyappid_invalidkey"></a>
### TestCase Name
AppManager_GetAppProperty_EmptyAppId_InvalidKey

### TestCase ID
AM_85

### TestCase Objective
Verify getAppProperty with empty appId and invalid key

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | GetAppProperty empty AppId InvalidKey | Invoke getAppProperty on org.rdk.AppManager with appId: "", key: "InvalidKey"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getAppProperty", "params": {"appId": "", "key": "InvalidKey"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_getappproperty_emptyappid_emptykey"></a>
### TestCase Name
AppManager_GetAppProperty_EmptyAppId_EmptyKey

### TestCase ID
AM_86

### TestCase Objective
Verify getAppProperty with empty appId and empty key

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get app property empty params | Invoke getAppProperty on org.rdk.AppManager with appId: "", key: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getAppProperty", "params": {"appId": "", "key": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_max_running_apps"></a>
### TestCase Name
AppManager_Max_Running_Apps

### TestCase ID
AM_87

### TestCase Objective
Verify the successful retrieval of the maximum number of running apps

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get max running apps | Invoke getMaxRunningApps on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getMaxRunningApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the max running apps count is returned successfully |

---

<a id="appmanager_getappproperty_validappid_validkey_pinlock"></a>
### TestCase Name
AppManager_GetAppProperty_ValidAppId_ValidKey_Pinlock

### TestCase ID
AM_88

### TestCase Objective
Verify getAppProperty with valid appId and valid key as pinlock

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get app property valid params | Invoke getAppProperty on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", key: "pinlock"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getAppProperty", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "key": "pinlock"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with empty/null response |

---

<a id="appmanager_getappproperty_validappid_validkey_inactivepriority"></a>
### TestCase Name
AppManager_GetAppProperty_ValidAppId_ValidKey_InactivePriority

### TestCase ID
AM_89

### TestCase Objective
Verify getAppProperty with valid appId and valid key as inactivePriority

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get app property valid params | Invoke getAppProperty on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>", key: "inactivePriority"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getAppProperty", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>", "key": "inactivePriority"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with empty/null response |

---

<a id="appmanager_getappproperty_numericappid_numerickey"></a>
### TestCase Name
AppManager_GetAppProperty_NumericAppId_NumericKey

### TestCase ID
AM_90

### TestCase Objective
Verify getAppProperty with numeric appId and numeric key

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get app property numeric params | Invoke getAppProperty on org.rdk.AppManager with appId: 123, key: 456<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getAppProperty", "params": {"appId": 123, "key": 456}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_activatesystemapp_valid_appid"></a>
### TestCase Name
AppManager_ActivateSystemApp_Valid_AppId

### TestCase ID
AM_91

### TestCase Objective
Verify activateSystemApp with a valid appId of an installed device application

### TestCase Pre-condition

#### TestCase Pre-condition 1: Start_System_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start system app | Start System App on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.startSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Activate system app | Invoke activateSystemApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.activateSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### TestCase Post-condition

#### TestCase Post-condition 1: Stop_System_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Stop system app | Stop System App on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.stopSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_activatesystemapp_invalid_appid"></a>
### TestCase Name
AppManager_ActivateSystemApp_Invalid_AppId

### TestCase ID
AM_92

### TestCase Objective
Verify activateSystemApp with an invalid appId that does not exist in the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Activate system app invalid AppId | Invoke activateSystemApp on org.rdk.AppManager with appId: "InvalidAppId"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.activateSystemApp", "params": {"appId": "InvalidAppId"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_activatesystemapp_empty_appid"></a>
### TestCase Name
AppManager_ActivateSystemApp_Empty_AppId

### TestCase ID
AM_93

### TestCase Objective
Verify activateSystemApp with an empty string as appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Activate system app empty AppId | Invoke activateSystemApp on org.rdk.AppManager with appId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.activateSystemApp", "params": {"appId": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_activatesystemapp_special_char_appid"></a>
### TestCase Name
AppManager_ActivateSystemApp_Special_Char_AppId

### TestCase ID
AM_94

### TestCase Objective
Verify activateSystemApp with an appId containing special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Activate system app special char | Invoke activateSystemApp on org.rdk.AppManager with appId: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.activateSystemApp", "params": {"appId": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_activatesystemapp_numeric_appid"></a>
### TestCase Name
AppManager_ActivateSystemApp_Numeric_AppId

### TestCase ID
AM_95

### TestCase Objective
Verify activateSystemApp with an appId containing only numeric characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Activate system app numeric AppId | Invoke activateSystemApp on org.rdk.AppManager with appId: 12345<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.activateSystemApp", "params": {"appId": 12345}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_activatesystemapp_without_param"></a>
### TestCase Name
AppManager_ActivateSystemApp_Without_Param

### TestCase ID
AM_96

### TestCase Objective
Verify activateSystemApp fails gracefully when called without parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Activate system app without param | Invoke activateSystemApp on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.activateSystemApp"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_deactivatesystemapp_valid_appid"></a>
### TestCase Name
AppManager_DeactivateSystemApp_Valid_AppId

### TestCase ID
AM_97

### TestCase Objective
Verify deactivateSystemApp with a valid appId of an installed device application

### TestCase Pre-condition

#### TestCase Pre-condition 1: Start_System_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start system app | Start System App on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.startSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 2 | Activate system app | Activate System App on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.activateSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Deactivate system app | Invoke deactivateSystemApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.deactivateSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### TestCase Post-condition

#### TestCase Post-condition 1: Stop_System_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Stop system app | Stop System App on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.stopSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_deactivatesystemapp_invalid_appid"></a>
### TestCase Name
AppManager_DeactivateSystemApp_Invalid_AppId

### TestCase ID
AM_98

### TestCase Objective
Verify deactivateSystemApp with an invalid appId that does not exist in the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Deactivate system app invalid AppId | Invoke deactivateSystemApp on org.rdk.AppManager with appId: "InvalidAppId"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.deactivateSystemApp", "params": {"appId": "InvalidAppId"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_deactivatesystemapp_empty_appid"></a>
### TestCase Name
AppManager_DeactivateSystemApp_Empty_AppId

### TestCase ID
AM_99

### TestCase Objective
Verify deactivateSystemApp with an empty string as appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Deactivate system app empty AppId | Invoke deactivateSystemApp on org.rdk.AppManager with appId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.deactivateSystemApp", "params": {"appId": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_deactivatesystemapp_special_char_appid"></a>
### TestCase Name
AppManager_DeactivateSystemApp_Special_Char_AppId

### TestCase ID
AM_100

### TestCase Objective
Verify deactivateSystemApp with an appId containing special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Deactivate system app special char | Invoke deactivateSystemApp on org.rdk.AppManager with appId: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.deactivateSystemApp", "params": {"appId": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_deactivatesystemapp_numeric_appid"></a>
### TestCase Name
AppManager_DeactivateSystemApp_Numeric_AppId

### TestCase ID
AM_101

### TestCase Objective
Verify deactivateSystemApp with an appId containing only numeric characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Deactivate system app numeric AppId | Invoke deactivateSystemApp on org.rdk.AppManager with appId: 12345<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.deactivateSystemApp", "params": {"appId": 12345}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_deactivatesystemapp_without_param"></a>
### TestCase Name
AppManager_DeactivateSystemApp_Without_Param

### TestCase ID
AM_102

### TestCase Objective
Verify deactivateSystemApp fails gracefully when called without parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Deactivate system app without param | Invoke deactivateSystemApp on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.deactivateSystemApp"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_hibernatesystemapp_valid_appid"></a>
### TestCase Name
AppManager_HibernateSystemApp_Valid_AppId

### TestCase ID
AM_103

### TestCase Objective
Verify hibernateSystemApp with a valid appId of an installed device application

### TestCase Pre-condition

#### TestCase Pre-condition 1: Start_System_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start system app | Start System App on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.startSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 2 | Activate system app | Activate System App on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.activateSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Hibernate system app | Invoke hibernateSystemApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.hibernateSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### TestCase Post-condition

#### TestCase Post-condition 1: Stop_System_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Stop system app | Stop System App on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.stopSystemApp", "params": {"appId": "<PACKAGEMANAGER_SYSTEM_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_hibernatesystemapp_invalid_appid"></a>
### TestCase Name
AppManager_HibernateSystemApp_Invalid_AppId

### TestCase ID
AM_104

### TestCase Objective
Verify hibernateSystemApp with an invalid appId that does not exist in the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Hibernate system app invalid AppId | Invoke hibernateSystemApp on org.rdk.AppManager with appId: "InvalidAppId"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.hibernateSystemApp", "params": {"appId": "InvalidAppId"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_hibernatesystemapp_empty_appid"></a>
### TestCase Name
AppManager_HibernateSystemApp_Empty_AppId

### TestCase ID
AM_105

### TestCase Objective
Verify hibernateSystemApp with an empty string as appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Hibernate system app empty AppId | Invoke hibernateSystemApp on org.rdk.AppManager with appId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.hibernateSystemApp", "params": {"appId": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_hibernatesystemapp_special_char_appid"></a>
### TestCase Name
AppManager_HibernateSystemApp_Special_Char_AppId

### TestCase ID
AM_106

### TestCase Objective
Verify hibernateSystemApp with an appId containing special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Hibernate system app special char | Invoke hibernateSystemApp on org.rdk.AppManager with appId: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.hibernateSystemApp", "params": {"appId": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_hibernatesystemapp_numeric_appid"></a>
### TestCase Name
AppManager_HibernateSystemApp_Numeric_AppId

### TestCase ID
AM_107

### TestCase Objective
Verify hibernateSystemApp with an appId containing only numeric characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Hibernate system app numeric AppId | Invoke hibernateSystemApp on org.rdk.AppManager with appId: 12345<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.hibernateSystemApp", "params": {"appId": 12345}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_hibernatesystemapp_without_param"></a>
### TestCase Name
AppManager_HibernateSystemApp_Without_Param

### TestCase ID
AM_108

### TestCase Objective
Verify hibernateSystemApp fails gracefully when called without parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Hibernate system app without param | Invoke hibernateSystemApp on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.hibernateSystemApp"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="appmanager_max_inactive_ramusage"></a>
### TestCase Name
AppManager_Max_Inactive_Ramusage

### TestCase ID
AM_109

### TestCase Objective
Verify the successful retrieval of the maximum inactive ram usage

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get max inactive ramusage | Invoke getMaxInactiveRamUsage on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getMaxInactiveRamUsage"}' http://127.0.0.1:9998/jsonrpc` | Verify that the max inactive ram usage is returned successfully |

---

<a id="appmanager_on_applifecyclestatechanged_event_after_close"></a>
### TestCase Name
AppManager_On_AppLifecycleStateChanged_Event_After_Close

### TestCase ID
AM_L2_01

### TestCase Objective
Verify that appLifecycleStateChanged event is received with correct parameters when an app is launched, closed

### TestCase Pre-condition

#### TestCase Pre-condition 1: Terminate_Existing_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check loaded apps | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 2 | Terminate app valid param | *(Conditional statement executed only if package/app is currently present)*<br>Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app valid params | Invoke launchApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 2 | Check AppLifecycleStateChanged event after launch | Listen for event Event_On_App_Lifecycle_State_Changed | Verify that event data is validated successfully |
| 3 | Close app valid params | Invoke closeApp on org.rdk.LifecycleManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.LifecycleManager.1.closeApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 4 | Check AppLifecycleStateChanged event after close | Listen for event Event_On_App_Lifecycle_State_Changed | Verify that event data is validated successfully |
| 5 | Terminate app valid param | Invoke terminateApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_on_applifecyclestatechanged_event_after_kill"></a>
### TestCase Name
AppManager_On_AppLifecycleStateChanged_Event_After_Kill

### TestCase ID
AM_L2_02

### TestCase Objective
Verify that appLifecycleStateChanged event is received with correct parameters when an app is launched, killed

### TestCase Pre-condition

#### TestCase Pre-condition 1: Terminate_Existing_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check loaded apps | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 2 | Terminate app valid param | *(Conditional statement executed only if package/app is currently present)*<br>Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app valid params | Invoke launchApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 2 | Check AppLifecycleStateChanged event after launch | Listen for event Event_On_App_Lifecycle_State_Changed | Verify that event data is validated successfully |
| 3 | Kill app valid param | Invoke killApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.killApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 4 | Check AppLifecycleStateChanged event after kill | Listen for event Event_On_App_Lifecycle_State_Changed | Verify that event data is validated successfully |

---

<a id="appmanager_on_applifecyclestatechanged_event_after_terminate"></a>
### TestCase Name
AppManager_On_AppLifecycleStateChanged_Event_After_Terminate

### TestCase ID
AM_L2_03

### TestCase Objective
Verify that appLifecycleStateChanged event is received with correct parameters when an app is launched, terminated

### TestCase Pre-condition

#### TestCase Pre-condition 1: Terminate_Existing_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check loaded apps | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 2 | Terminate app valid param | *(Conditional statement executed only if package/app is currently present)*<br>Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app valid params | Invoke launchApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 2 | Check AppLifecycleStateChanged event after launch | Listen for event Event_On_App_Lifecycle_State_Changed | Verify that event data is validated successfully |
| 3 | Terminate app valid param | Invoke terminateApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 4 | Check AppLifecycleStateChanged event after terminate | Listen for event Event_On_App_Lifecycle_State_Changed | Verify that event data is validated successfully |

---

<a id="appmanager_app_launch_twice"></a>
### TestCase Name
AppManager_App_Launch_Twice

### TestCase ID
AM_L2_04

### TestCase Objective
Check that an app can be launched successfully after terminating the app which is launched previously

### TestCase Pre-condition

#### TestCase Pre-condition 1: Terminate_Existing_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check loaded apps | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 2 | Terminate app valid param | *(Conditional statement executed only if package/app is currently present)*<br>Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app first time | Invoke launchApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 2 | Check AppLifecycleStateChanged event after launch | Listen for event Event_On_App_Lifecycle_State_Changed | Verify that event data is validated successfully |
| 3 | Terminate app valid param | Invoke terminateApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 4 | Launch app second time | Invoke launchApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 5 | Check AppLifecycleStateChanged event after launch | Listen for event Event_On_App_Lifecycle_State_Changed | Verify that event data is validated successfully |
| 6 | Terminate app valid param | Invoke terminateApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_get_loaded_apps_after_launch"></a>
### TestCase Name
AppManager_Get_Loaded_Apps_After_Launch

### TestCase ID
AM_L2_05

### TestCase Objective
Verify that the launched app is reflected in the list of loaded apps

### TestCase Pre-condition

#### TestCase Pre-condition 1: Terminate_Existing_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check loaded apps | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 2 | Terminate app valid param | *(Conditional statement executed only if package/app is currently present)*<br>Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app valid params | Invoke launchApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 2 | Check AppLifecycleStateChanged event after launch | Listen for event Event_On_App_Lifecycle_State_Changed | Verify that event data is validated successfully |
| 3 | Get loaded apps after launch | Invoke getLoadedApps on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |

### TestCase Post-condition

#### TestCase Post-condition 1: Terminate_the_Launched_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Terminate app valid param | Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_get_loaded_apps_after_close"></a>
### TestCase Name
AppManager_Get_Loaded_Apps_After_Close

### TestCase ID
AM_L2_06

### TestCase Objective
Verify that the closed app is no longer reflected in the list of loaded apps

### TestCase Pre-condition

#### TestCase Pre-condition 1: Terminate_Existing_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check loaded apps | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 2 | Terminate app valid param | *(Conditional statement executed only if package/app is currently present)*<br>Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app valid params | Invoke launchApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 2 | Check AppLifecycleStateChanged event after launch | Listen for event Event_On_App_Lifecycle_State_Changed | Verify that event data is validated successfully |
| 3 | Close app valid param | Invoke closeApp on org.rdk.LifecycleManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.LifecycleManager.1.closeApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 4 | Get loaded apps after close | Invoke getLoadedApps on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |

### TestCase Post-condition

#### TestCase Post-condition 1: Terminate_the_Launched_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Terminate app valid param | Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="appmanager_get_loaded_apps_after_kill"></a>
### TestCase Name
AppManager_Get_Loaded_Apps_After_Kill

### TestCase ID
AM_L2_07

### TestCase Objective
Verify that the killed app is no longer reflected in the list of loaded apps

### TestCase Pre-condition

#### TestCase Pre-condition 1: Terminate_Existing_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check loaded apps | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 2 | Terminate app valid param | *(Conditional statement executed only if package/app is currently present)*<br>Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app valid params | Invoke launchApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 2 | Check AppLifecycleStateChanged event after launch | Listen for event Event_On_App_Lifecycle_State_Changed | Verify that event data is validated successfully |
| 3 | Kill app valid param | Invoke killApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.killApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 4 | Get loaded apps after kill | Invoke getLoadedApps on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |

---

<a id="appmanager_get_loaded_apps_after_terminate"></a>
### TestCase Name
AppManager_Get_Loaded_Apps_After_Terminate

### TestCase ID
AM_L2_08

### TestCase Objective
Verify that the terminated app is no longer reflected in the list of loaded apps

### TestCase Pre-condition

#### TestCase Pre-condition 1: Terminate_Existing_App

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check loaded apps | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 2 | Terminate app valid param | *(Conditional statement executed only if package/app is currently present)*<br>Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Launch app valid params | Invoke launchApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.launchApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 2 | Check AppLifecycleStateChanged event after launch | Listen for event Event_On_App_Lifecycle_State_Changed | Verify that event data is validated successfully |
| 3 | Terminate app valid param | Invoke terminateApp on org.rdk.AppManager with appId: "<PACKAGEMANAGER_APPLICATION_NAME>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 4 | Get loaded apps after terminate | Invoke getLoadedApps on org.rdk.AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |

## Plugin Post-conditions


### Plugin Post-condition 1: Unregister_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unsubscribe from the onAppLifecycleStateChanged event | Unregister the WebSocket event listener for `onAppLifecycleStateChanged` to stop receiving `onAppLifecycleStateChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.unregister", "params": {"event": "onAppLifecycleStateChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |

### Plugin Post-condition 2: Uninstall_Package

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check loaded apps | Get loaded apps from AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.getLoadedApps"}' http://127.0.0.1:9998/jsonrpc` | Verify that the loaded apps information is returned successfully |
| 2 | Terminate app valid param | *(Conditional statement executed only if package/app is currently present)*<br>Terminate app on AppManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppManager.1.terminateApp", "params": {"appId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |
| 3 | Check package info | Get packages from AppPackageManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppPackageManager.1.listPackages"}' http://127.0.0.1:9998/jsonrpc` | Verify that the package list is returned successfully |
| 4 | Uninstall existing package | *(Conditional statement executed only if package/app is currently present)*<br>Uninstall on AppPackageManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppPackageManager.1.uninstall", "params": {"packageId": "<PACKAGEMANAGER_APPLICATION_NAME>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

## Test Attributes

**Supported Models** : IPSTB, RPI-Client

**Estimated duration** : 15 mins

**Priority** : High

**Release Version** : M147

<div align="right"><a href="#testscript-name">Go to Top</a></div>
