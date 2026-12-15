## TestScript Name
RDKV_CERT_AVS_PreinstallManager

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [PreinstallManager_StartPreInstall_ForceInstall_True](#preinstallmanager_startpreinstall_forceinstall_true)
   - [PreinstallManager_StartPreInstall_ForceInstall_False](#preinstallmanager_startpreinstall_forceinstall_false)
   - [PreinstallManager_StartPreInstall_Empty](#preinstallmanager_startpreinstall_empty)
   - [PreinstallManager_StartPreInstall_Invalid_String](#preinstallmanager_startpreinstall_invalid_string)
   - [PreinstallManager_StartPreInstall_Number](#preinstallmanager_startpreinstall_number)
   - [PreinstallManager_StartPreInstall_Without_Parameter](#preinstallmanager_startpreinstall_without_parameter)
   - [PreinstallManager_StartPreInstall_Special_Characters](#preinstallmanager_startpreinstall_special_characters)
   - [PreinstallManager_StartPreInstall_Very_Long_String](#preinstallmanager_startpreinstall_very_long_string)
   - [PreinstallManager_StartPreInstall_Null_Parameter](#preinstallmanager_startpreinstall_null_parameter)
   - [PreinstallManager_StartPreInstall_CaseSensitive](#preinstallmanager_startpreinstall_casesensitive)
   - [PreinstallManager_GetPreInstallState](#preinstallmanager_getpreinstallstate)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **PreinstallManager** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.PreinstallManager` (version 1)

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

### Plugin Pre-condition 5: Activate_PreinstallManager_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of PreinstallManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.PreinstallManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate PreinstallManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.PreinstallManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check active status of PreinstallManager plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.PreinstallManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

## Test Cases

<a id="preinstallmanager_startpreinstall_forceinstall_true"></a>
### TestCase Name
PreinstallManager_StartPreInstall_ForceInstall_True

### TestCase ID
PIM_01

### TestCase Objective
Check StartPreInstall method behavior when forceInstall is true

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | StartPreInstall ForceInstall true | Invoke startPreinstall on org.rdk.PreinstallManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.PreinstallManager.1.startPreinstall", "params": {"forceInstall": true}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="preinstallmanager_startpreinstall_forceinstall_false"></a>
### TestCase Name
PreinstallManager_StartPreInstall_ForceInstall_False

### TestCase ID
PIM_02

### TestCase Objective
Check StartPreInstall method behavior when forceInstall is false

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | StartPreInstall ForceInstall false | Invoke startPreinstall on org.rdk.PreinstallManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.PreinstallManager.1.startPreinstall", "params": {"forceInstall": false}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with null/empty result |

---

<a id="preinstallmanager_startpreinstall_empty"></a>
### TestCase Name
PreinstallManager_StartPreInstall_Empty

### TestCase ID
PIM_03

### TestCase Objective
Check StartPreInstall method behavior when forceInstall is empty

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start pre-install with empty parameters (error case) | Invoke startPreinstall on org.rdk.PreinstallManager with forceInstall: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.PreinstallManager.1.startPreinstall", "params": {"forceInstall": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="preinstallmanager_startpreinstall_invalid_string"></a>
### TestCase Name
PreinstallManager_StartPreInstall_Invalid_String

### TestCase ID
PIM_04

### TestCase Objective
Check StartPreInstall method behavior when forceInstall is an invalid string

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | StartPreInstall invalid string | Invoke startPreinstall on org.rdk.PreinstallManager with forceInstall: "invalid_string"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.PreinstallManager.1.startPreinstall", "params": {"forceInstall": "invalid_string"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="preinstallmanager_startpreinstall_number"></a>
### TestCase Name
PreinstallManager_StartPreInstall_Number

### TestCase ID
PIM_05

### TestCase Objective
Check StartPreInstall method behavior when forceInstall is a number

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start pre-install with numeric appId (error case) | Invoke startPreinstall on org.rdk.PreinstallManager with forceInstall: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.PreinstallManager.1.startPreinstall", "params": {"forceInstall": 123}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="preinstallmanager_startpreinstall_without_parameter"></a>
### TestCase Name
PreinstallManager_StartPreInstall_Without_Parameter

### TestCase ID
PIM_06

### TestCase Objective
Check StartPreInstall method behavior when called without parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | StartPreInstall without parameter | Invoke startPreinstall on org.rdk.PreinstallManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.PreinstallManager.1.startPreinstall"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="preinstallmanager_startpreinstall_special_characters"></a>
### TestCase Name
PreinstallManager_StartPreInstall_Special_Characters

### TestCase ID
PIM_07

### TestCase Objective
Check StartPreInstall method behavior with special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | StartPreInstall special characters | Invoke startPreinstall on org.rdk.PreinstallManager with forceInstall: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.PreinstallManager.1.startPreinstall", "params": {"forceInstall": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="preinstallmanager_startpreinstall_very_long_string"></a>
### TestCase Name
PreinstallManager_StartPreInstall_Very_Long_String

### TestCase ID
PIM_08

### TestCase Objective
Check StartPreInstall method behavior with very long string parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | StartPreInstall very long string | Invoke startPreinstall on org.rdk.PreinstallManager with forceInstall: "this_is_a_very_long_string_that_exceeds_normal_parameter_length_to_test_buffer_overflow_or_length_validation_mechanisms"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.PreinstallManager.1.startPreinstall", "params": {"forceInstall": "this_is_a_very_long_string_that_exceeds_normal_parameter_length_to_test_buffer_overflow_or_length_validation_mechanisms"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="preinstallmanager_startpreinstall_null_parameter"></a>
### TestCase Name
PreinstallManager_StartPreInstall_Null_Parameter

### TestCase ID
PIM_09

### TestCase Objective
Check StartPreInstall method behavior when forceInstall parameter is null

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | StartPreInstall null parameter | Invoke startPreinstall on org.rdk.PreinstallManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.PreinstallManager.1.startPreinstall", "params": {"forceInstall": null}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="preinstallmanager_startpreinstall_casesensitive"></a>
### TestCase Name
PreinstallManager_StartPreInstall_CaseSensitive

### TestCase ID
PIM_10

### TestCase Objective
Check StartPreInstall method behavior with case variations of boolean

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | StartPreInstall CaseSensitive TRUE | Invoke startPreinstall on org.rdk.PreinstallManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.PreinstallManager.1.startPreinstall", "params": {"forceInstall": true}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message `ERROR_GENERAL` |

---

<a id="preinstallmanager_getpreinstallstate"></a>
### TestCase Name
PreinstallManager_GetPreInstallState

### TestCase ID
PIM_11

### TestCase Objective
Check getPreinstallState method behavior

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check pre-install state transition | Invoke getPreinstallState on org.rdk.PreinstallManager<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.PreinstallManager.1.getPreinstallState"}' http://127.0.0.1:9998/jsonrpc` | Verify that the maintenance status transitions through `NOT_STARTED`, `IN_PROGRESS`, and `COMPLETED` states  |

## Plugin Post-conditions

_No plugin-level post-conditions defined_

## Test Attributes

**Supported Models** : IPSTB, RPI-Client

**Estimated duration** : 20 mins

**Priority** : High

**Release Version** : M147

<div align="right"><a href="#testscript-name">Go to Top</a></div>
