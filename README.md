# Mobile Automation Framework

[![Mobile Automation Tests](https://github.com/Robert12222/mobile-automation-framework/actions/workflows/mobile-tests.yml/badge.svg?branch=main)](https://github.com/Robert12222/mobile-automation-framework/actions/workflows/mobile-tests.yml)

[![Mobile Automation Tests - Parallel](https://github.com/Robert12222/mobile-automation-framework/actions/workflows/mobile-tests-parallel.yml/badge.svg?branch=main)](https://github.com/Robert12222/mobile-automation-framework/actions/workflows/mobile-tests-parallel.yml)

A modular and scalable mobile test automation framework built using
Python, Appium, Selenium and Pytest.

The framework is designed with maintainability, scalability,
reusability and separation of concerns in mind.

Currently supports Android application testing using the
UiAutomator2 driver, sequential and parallel test execution,
JSON data-driven testing, automated failure diagnostics and
continuous integration through GitHub Actions.

## Technology Stack

- Python
- Appium
- UiAutomator2
- Selenium WebDriver
- Pytest
- Pytest HTML
- Pytest-xdist
- Python Dotenv
- JSON
- Android Studio
- Android SDK
- Android Debug Bridge (ADB)
- Android Emulator
- Git
- GitHub
- GitHub Actions
- YAML
- Visual Studio Code

## Framework Features

### Test Automation Architecture

- Page Object Model (POM)
- Driver Factory design pattern
- Reusable BasePage methods
- Centralised environment configuration
- Centralised Android capabilities configuration
- Centralised explicit waits with descriptive timeout messages
- Stale element recovery for supported element interactions
- Application foreground and main-screen readiness checks
- Targeted Pixel Launcher ANR dialogue recovery
- XPath-based text lookup and bounded scroll gestures
- Pytest fixtures
- Automated test setup and teardown
- Independent Appium sessions
- Smoke and regression test execution
- Positive and negative test scenarios

### Data-Driven Testing

- External JSON test data
- Reusable test data loader
- Pytest parameterisation
- Custom test case identifiers
- Positive and negative data-driven scenarios
- Separation of test data from test logic

### Parallel Test Execution

- Parallel execution using Pytest-xdist
- Multiple Android emulator support
- Dynamic worker-based device allocation
- Dynamic UiAutomator2 system port allocation
- Environment-based device configuration
- Independent Appium sessions per worker
- Automatic test distribution
- Worker count configuration validation
- Duplicate device configuration validation
- Sequential execution support
- Combined local HTML reporting
- Independent CI matrix runners with deterministic test sharding
- Separate HTML reports and artifacts per CI shard

### Reporting and Failure Diagnostics

- Centralised logging
- Automatic screenshots on test failure
- Embedded failure screenshots
- HTML test reporting
- XML page source capture
- Application diagnostics capture
- Automatic device-specific Android Logcat capture on failure
- Android Logcat attachment in HTML reports
- Worker-specific diagnostic filenames
- Device UDID and system port identification
- Appium session identification
- Current application package and activity identification

### Continuous Integration

- Dependency management
- Git version control
- Continuous integration using GitHub Actions
- Automated Android emulator provisioning in CI
- Automated test execution on pushes and pull requests
- Manual CI workflow execution
- CI test artifact publishing
- GitHub Actions workflow status badges
- Android boot, ADB authentication and Settings search readiness checks
- Two-runner matrix execution with isolated emulator environments

## Project Structure

```text
MobileAutomation/
|
|-- .github/
|   |-- workflows/
|       |-- mobile-tests.yml
|       |-- mobile-tests-parallel.yml
|
|-- config/
|   |-- __init__.py
|   |-- capabilities.py
|   |-- settings.py
|
|-- drivers/
|   |-- __init__.py
|   |-- driver_factory.py
|
|-- pages/
|   |-- __init__.py
|   |-- base_page.py
|   |-- settings_page.py
|
|-- tests/
|   |-- __init__.py
|   |-- test_settings.py
|
|-- test_data/
|   |-- settings_data.json
|
|-- utils/
|   |-- __init__.py
|   |-- logger.py
|   |-- data_loader.py
|   |-- search_readiness.py
|   |-- test_sharding.py
|
|-- reports/
|-- screenshots/
|
|-- .env
|-- .env.example
|-- .gitignore
|-- conftest.py
|-- pytest.ini
|-- requirements.txt
|-- README.md
```

The reports and screenshots directories are generated during
test execution as required and excluded from version control.

The local .env file is also excluded from version control.

## Framework Architecture

```text
                 Pytest Test Cases
                         |
                         v
                 Page Object Model
                         |
                         v
                Reusable BasePage
                         |
                         v
                  Appium Driver
                         |
                         v
               Android Application
```

Driver creation and configuration are managed separately:

```text
                    .env
                      |
                      v
                  Settings
                      |
                      v
              Android Capabilities
                      |
                      v
                Driver Factory
                      |
                      v
                Appium Session
```

This architecture separates test logic, application interactions,
driver management and environment configuration.

## Prerequisites

Ensure the following are installed and configured for local
test execution:

- Python
- Node.js and npm
- Java Development Kit (JDK)
- Android Studio and Android SDK
- Android Emulator
- Appium Server
- Appium UiAutomator2 Driver
- Git

Ensure the Android SDK platform-tools directory is available
through the system PATH so that ADB commands can be executed.

## Tested Environment

| Component | Version |
| --- | --- |
| Python | 3.15.2 |
| Node.js | 26.14.0 |
| Java | 25 |
| Appium | 3.9.1 |
| UiAutomator2 | 8.7.3 |
| Pytest | 9.2.0 |
| Pytest-xdist | 3.8.0 |
| Pytest HTML | 4.2.0 |
| Android | 14 |
| Android API Level | 34 |
| Local Emulator | Pixel 7 Pro |
| Local Operating System | Windows 11 |

Python dependencies are managed through requirements.txt.

## Installation

Clone the repository:

```powershell
git clone https://github.com/Robert12222/mobile-automation-framework.git
```

Navigate to the project directory:

```powershell
cd mobile-automation-framework
```

Create a Python virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install project dependencies:

```powershell
python -m pip install -r requirements.txt
```

Install the tested Appium version if required:

```powershell
npm install -g appium@3.9.1
```

Install the tested UiAutomator2 driver version:

```powershell
appium driver install uiautomator2@8.7.3
```

Verify the installed Appium drivers:

```powershell
appium driver list --installed
```

## Environment Configuration

Create a local environment configuration file:

```powershell
Copy-Item .env.example .env
```

Update the environment variables to match your device,
application and Appium server configuration.

### Example Configuration

```env
# Appium server configuration
APPIUM_SERVER_URL=http://127.0.0.1:4723

# Android device configuration
PLATFORM_NAME=Android
AUTOMATION_NAME=UiAutomator2
DEVICE_NAME=Pixel 7 Pro
DEVICE_UDID=emulator-5554
PLATFORM_VERSION=14

# Application configuration
APP_PACKAGE=com.android.settings
APP_ACTIVITY=.Settings
NO_RESET=true

# Framework configuration
EXPLICIT_WAIT=20

# Parallel execution configuration
DEVICE_UDIDS=emulator-5554,emulator-5556
SYSTEM_PORT=8200
```

### Environment Variables

| Variable | Description |
| --- | --- |
| APPIUM_SERVER_URL | Appium server endpoint |
| PLATFORM_NAME | Mobile operating system |
| AUTOMATION_NAME | Appium automation driver |
| DEVICE_NAME | Android device name |
| DEVICE_UDID | Device identifier for sequential execution |
| PLATFORM_VERSION | Android operating system version |
| APP_PACKAGE | Android application package |
| APP_ACTIVITY | Android application activity |
| NO_RESET | Preserve application data between sessions |
| EXPLICIT_WAIT | Default explicit wait timeout in seconds |
| DEVICE_UDIDS | Comma-separated device identifiers for parallel execution |
| SYSTEM_PORT | Starting UiAutomator2 system port |

The .env file is excluded from Git version control.

The .env.example file provides a reusable configuration
template for setting up the framework in different environments.

DEVICE_UDIDS can remain empty when only sequential execution
is required.

## Starting the Test Environment

Start the Android emulator using Android Studio Device Manager.

Verify the device connection:

```powershell
adb devices
```

Example output:

```text
List of devices attached
emulator-5554    device
```

For parallel execution, start multiple Android emulators.

Example output:

```text
List of devices attached
emulator-5554    device
emulator-5556    device
```

Ensure all configured devices are connected and online.

Start the Appium server in a separate terminal:

```powershell
appium
```

Verify that the Appium server is running by accessing:

```text
http://127.0.0.1:4723/status
```

A single Appium server can manage multiple independent
Android automation sessions.

### Recommended Local Emulator Configuration

The following configuration was used as a starting point for stable
local two-emulator execution on a Windows 11 laptop with a Ryzen 9
5900HX, 64 GB RAM and NVIDIA RTX 3070 Laptop GPU:

| Setting | Recommended local configuration |
| --- | --- |
| Device profile | Pixel 7 Pro |
| System image | Android 14 (API 34), Google Play, x86_64 |
| RAM per emulator | 4096 MB |
| CPU cores per emulator | 4 |
| Graphics | Hardware acceleration where supported |
| Boot | Cold boot after configuration changes |

On Windows hybrid-GPU systems, the emulator.exe and
qemu-system-x86_64.exe applications can be assigned the high-performance
GPU preference under Settings > System > Display > Graphics.
Restart the emulators after changing their configuration.

Verify the memory available inside each running emulator:

```powershell
adb -s emulator-5554 shell cat /proc/meminfo | Select-String "MemTotal"
adb -s emulator-5556 shell cat /proc/meminfo | Select-String "MemTotal"
```

The local devices reported approximately 4 GB of guest RAM each after
optimisation. These settings are recommendations, not minimum framework
requirements or changes required in the CI workflow. GPU preference does
not guarantee that every rendering operation uses the discrete GPU.

### Element Synchronisation and Application Lifecycle

BasePage centralises presence, visibility, clickability and invisibility
waits. Timeout errors include the operation, locator and configured
wait duration. Supported interactions recover from stale element
references by locating the element again.

SettingsPage restarts the target application and checks foreground
and main-screen readiness before navigation. Text-based scrolling uses
XPath lookup and bounded mobile scroll gestures instead of the deprecated
ANDROID_UIAUTOMATOR locator strategy.

Earlier local failures included an Android Settings application not
responding (ANR) dialog. Failure screenshots and diagnostic logs helped
identify this condition. Subsequent runs passed after emulator and
framework improvements; the individual contribution of each change
has not been isolated.

### Settings Search Readiness

Before running the parallel CI test shards, the framework checks that
Settings search returns results for Wi-Fi, Bluetooth and Display.
The readiness utility opens a dedicated Appium session for each configured
device, restarts Settings before each query, and retries unverified queries
within a nominal 180-second retry window with five-second intervals.
Individual driver operations can extend the elapsed time beyond this window.

Run locally after starting Appium and all configured devices:

```powershell
python -m utils.search_readiness
```

Configure DEVICE_UDIDS before running this utility. Failed readiness attempts
capture screenshots and XML page sources in `reports/`. The utility closes
its Appium session and fails if any configured device remains unready.

### Pixel Launcher ANR Recovery

The page layer includes targeted recovery for the known Pixel Launcher
application-not-responding dialogue. This is intended to remove a specific
emulator obstruction, not to suppress arbitrary application failures.
Normal regression execution passed after the change; recovery against a
live ANR has not yet been independently demonstrated in a successful run.

## Running Tests

### Run All Tests Sequentially

```powershell
python -m pytest -n 0 -v
```

### Run Smoke Tests

```powershell
python -m pytest -n 0 -m smoke -v
```

### Run Regression Tests

```powershell
python -m pytest -n 0 -m regression -v
```

### Run Mobile Tests

```powershell
python -m pytest -n 0 -m mobile -v
```

### Run a Specific Test File

```powershell
python -m pytest tests/test_settings.py -n 0 -v
```

### Run a Specific Test Case

```powershell
python -m pytest tests/test_settings.py::test_settings_search_is_displayed -n 0 -v
```

### Run Tests with Live Logging

```powershell
python -m pytest -n 0 -v -s
```

### Run Tests in Parallel

```powershell
python -m pytest -n 2 -v
```

### Run Regression Tests in Parallel

```powershell
python -m pytest -n 2 -m regression -v
```

## Parallel Execution Implementation

The framework supports parallel mobile test execution
using Pytest-xdist.

Tests are automatically distributed across multiple
Pytest workers, with each worker assigned an independent
Android device and UiAutomator2 system port.

### Parallel Execution Architecture

```text
                  Pytest-xdist
                       |
             Automatic Distribution
                       |
          +------------+------------+
          |                         |
          v                         v
      Worker gw0                Worker gw1
          |                         |
      Driver Factory            Driver Factory
          |                         |
      System Port 8200          System Port 8201
          |                         |
          +------------+------------+
                       |
                       v
               Appium Server
              127.0.0.1:4723
                       |
          +------------+------------+
          |                         |
          v                         v
     emulator-5554             emulator-5556
       Android 14                Android 14
          |                         |
          +------------+------------+
                       |
                       v
              Combined HTML Report
```

### Dynamic Device Allocation

Devices are configured through the DEVICE_UDIDS
environment variable:

```env
DEVICE_UDIDS=emulator-5554,emulator-5556
SYSTEM_PORT=8200
```

The framework dynamically assigns devices and system ports
according to the Pytest worker index.

| Worker | Device UDID | System Port |
| --- | --- | --- |
| gw0 | emulator-5554 | 8200 |
| gw1 | emulator-5556 | 8201 |

System ports are calculated using:

```text
System Port = Base System Port + Worker Index
```

Additional devices can be configured without modifying
the Python source code.

For example:

```env
DEVICE_UDIDS=emulator-5554,emulator-5556,emulator-5558
SYSTEM_PORT=8200
```

Once all three devices are running, execute:

```powershell
python -m pytest -n 3 -v
```

### Worker Configuration Validation

The framework validates explicit worker counts against
the number of configured devices.

If three workers are requested when only two devices
are configured:

```powershell
python -m pytest -n 3 -v
```

The framework returns:

```text
ERROR: Requested 3 workers, but only 2 devices are configured.
```

Duplicate device identifiers are also rejected during
explicit parallel execution configuration validation.

This prevents multiple workers from being assigned
the same configured Android device.

Use explicit worker counts rather than automatic
worker selection with -n auto.

Device connectivity should be verified using adb devices
before starting test execution.

### Sequential Execution Compatibility

The framework continues to support single-device execution.

When parallel execution is disabled, the framework uses
DEVICE_UDID and SYSTEM_PORT from the environment configuration.

```powershell
python -m pytest -n 0 -v
```

This allows the same framework to support both local
multi-device testing and single-device CI environments.

## Performance Benchmark

The 12-test Android regression suite was benchmarked locally using
sequential and two-worker parallel execution.

### Local Results (4–9 December 2026)

| Execution Mode | Workers | Tests Passed | Warnings | Duration |
| --- | --- | --- | --- | --- |
| Sequential | 1 | 12/12 | 0 | 121.40 seconds |
| Parallel | 2 | 12/12 | 0 | 69.56 seconds |

| Metric | Result |
| --- | --- |
| Execution time saved | 51.84 seconds |
| Execution time reduction | 42.7% |
| Execution speedup | 1.75x |
| Test pass rate | 100% |

### Historical Successful Runs

| Execution Mode | Workers | Tests Passed | Duration |
| --- | --- | --- | --- |
| Earlier sequential baseline | 1 | 12/12 | 152.37 seconds |
| Initial parallel | 2 | 12/12 | 85.55 seconds |
| Dynamic parallel | 2 | 12/12 | 79.23 seconds |
| Earlier parallel benchmark | 2 | 12/12 | 78.32 seconds |
| Parallel after Logcat integration | 2 | 12/12 | 91.33 seconds |
| Optimised parallel run 1 | 2 | 12/12 | 80.29 seconds |
| Optimised parallel run 2 | 2 | 12/12 | 76.79 seconds |
| Optimised parallel run 3 | 2 | 12/12 | 71.27 seconds |
| Updated BasePage parallel run | 2 | 12/12 | 72.26 seconds |
| Latest local parallel run (9 December) | 2 | 12/12 | 69.56 seconds |

The earlier 152.37-second sequential and 78.32-second parallel runs
showed a 48.6% time reduction. The latest comparison uses the 4 December sequential baseline and
the 9 December parallel result; these are not a same-revision controlled benchmark.

Four consecutive successful parallel runs produced 48 passing test
executions. The latest parallel and sequential runs also completed
without the previous locator deprecation warning.

These are individual local runs, not averaged or controlled benchmarks.
Actual execution times depend on hardware, emulator configuration,
resource utilisation and application behaviour. Improvements cannot be
attributed to any single configuration or code change without controlled
benchmarking. Logcat capture runs on failure.

## Data-Driven Testing Implementation

The framework supports external JSON test data to separate
test inputs and expected results from test implementation.

Test data is stored in:

```text
test_data/settings_data.json
```

Example test data:

```json
{
    "valid_searches": [
        {
            "id": "wifi",
            "query": "Wi-Fi",
            "expected_result": "Wi-Fi"
        },
        {
            "id": "bluetooth",
            "query": "Bluetooth",
            "expected_result": "Bluetooth"
        },
        {
            "id": "display",
            "query": "Display",
            "expected_result": "Display"
        }
    ],
    "invalid_searches": [
        {
            "id": "invalid-query",
            "query": "zzzzinvalid123"
        },
        {
            "id": "nonexistent-setting",
            "query": "nonexistentsetting999"
        }
    ]
}
```

The reusable data loader is located at:

```text
utils/data_loader.py
```

Pytest parameterisation generates independent test cases
from the external test data.

Example test identifiers:

```text
test_valid_settings_search[wifi]
test_valid_settings_search[bluetooth]
test_valid_settings_search[display]
test_invalid_settings_search[invalid-query]
test_invalid_settings_search[nonexistent-setting]
```

Additional scenarios can be introduced by extending the
JSON test data without duplicating test implementation.

## Test Reporting

The framework automatically generates an HTML test report
through the Pytest configuration.

Reports are generated at:

```text
reports/report.html
```

Generate a self-contained HTML report explicitly:

```powershell
python -m pytest -n 0 -v --html=reports/report.html --self-contained-html
```

Generate a combined parallel execution report:

```powershell
python -m pytest -n 2 -v --html=reports/report.html --self-contained-html
```

Open the report:

```powershell
Start-Process reports/report.html
```

The report provides:

- Test execution results
- Passed and failed tests
- Test execution duration
- Environment information
- Failure details
- Embedded failure screenshots
- Application diagnostics
- Android Logcat attachment (last 200 lines) on failure
- Combined results from parallel workers

## Logging

The framework uses Python's logging module to provide
visibility into test execution.

Logging includes:

- Test lifecycle events
- Pytest worker identification
- Assigned Android device
- Assigned UiAutomator2 system port
- Appium server connection
- Appium session creation
- Element identification
- Element interactions
- Test teardown
- Screenshot capture
- XML page source capture
- Application diagnostics capture
- Android Logcat capture and attachment status
- Error information

Centralised logging improves debugging, traceability
and investigation of test failures.

## Failure Handling

When a test fails during its execution phase, the framework
automatically attempts to capture diagnostic information
before closing the Appium session.

### Failure Diagnostic Artifacts

The framework captures:

- PNG failure screenshot
- XML Android UI hierarchy
- TXT application diagnostics
- TXT Android Logcat output
- Android Logcat excerpt attached to the HTML report
- Embedded HTML report screenshot
- Application diagnostics attached to the HTML report

Diagnostic files are stored in:

```text
screenshots/
```

### Worker-Specific Filenames

Failure artifacts include the worker ID, test name
and a timestamp with microsecond precision.

Example:

```text
screenshots/
|
|-- gw0_test_settings_search_is_displayed_TIMESTAMP.png
|-- gw0_test_settings_search_is_displayed_TIMESTAMP.xml
|-- gw0_test_settings_search_is_displayed_TIMESTAMP.txt
|-- gw0_test_settings_search_is_displayed_TIMESTAMP_logcat.txt
```

Worker-specific filenames help prevent artifact collisions
during parallel test execution.

### Application Diagnostics

The diagnostics file includes:

- Test name
- Timestamp
- Pytest worker ID
- Android device UDID
- UiAutomator2 system port
- Appium session ID
- Current application package
- Current application activity

Example:

```text
Test: test_settings_search_is_displayed
Timestamp: 20261204_105030_823072
Worker ID: gw0
Device UDID: emulator-5554
System port: 8200
Session ID: <Appium session ID>
Current package: com.android.settings
Current activity: .Settings
```

Each diagnostic capture operation is handled independently.

Diagnostic capture errors are logged to support failure
investigation without unnecessarily preventing the
remaining diagnostic operations.

### Android Logcat Capture

On a test execution failure, the framework attempts to collect
Android Logcat output from the device assigned to the failing
Pytest worker before closing its Appium session.

The capture uses device-specific ADB commands so parallel workers
collect logs from their own Android devices. The configured capture
requests up to 3,000 recent Logcat entries and uses a 30-second
command timeout. The last 200 lines are attached to the HTML report
under Android Logcat - Last 200 Lines.

Logcat files are saved in the screenshots directory with the worker
ID, test name and timestamp. Sequential execution uses the master
worker identifier, while parallel execution uses identifiers such
as gw0 and gw1.

Capture errors are logged independently to preserve the original
test failure and allow other diagnostic operations to complete.

To inspect the latest saved Logcat file locally:

```powershell
Get-ChildItem screenshots -Filter "*_logcat.txt" |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 1 |
    Get-Content -Tail 20
```

Logcat output can include Android system messages, Appium activity,
process IDs, timestamps and application diagnostic information.
Review diagnostic artifacts for sensitive information before sharing.

### Parallel Failure Verification

Failure handling was validated by intentionally failing
one test during a two-worker parallel execution run.

| Verification | Result |
| --- | --- |
| Intentional failure captured | Passed |
| Remaining 11 tests completed | Passed |
| Embedded failure screenshot | Passed |
| PNG screenshot generated | Passed |
| XML page source generated | Passed |
| TXT diagnostics generated | Passed |
| Worker identification | Passed |
| Device identification | Passed |
| System port identification | Passed |
| Appium session teardown | Passed |
| Combined HTML report | Passed |

The intentional failure was subsequently removed and
all 12 tests passed during the final parallel regression run.

### Logcat Failure Verification

Logcat capture was validated using a temporary intentional assertion
failure in the smoke test. The assertion was removed after verification.

| Verification | Result |
| --- | --- |
| Parallel execution with two workers | 11 passed, 1 intentional failure |
| Sequential smoke execution | 1 intentional failure, 11 deselected |
| Worker-specific Logcat files | Verified |
| Android Logcat HTML attachment | Verified |
| Saved Logcat contents | Verified |
| Appium session teardown | Verified |
| Parallel regression after Logcat integration | 12/12 passed in 91.33 seconds |
| CI verification of failure-triggered Logcat capture | Not independently verified |

## Current Test Coverage

The framework currently contains 12 automated Android
test scenarios.

| Test Scenario | Test Type |
| --- | --- |
| Verify Settings search is displayed | Smoke / Regression |
| Verify Network and Internet navigation | Regression |
| Verify Connected Devices navigation | Regression |
| Verify Apps navigation | Regression |
| Verify Display navigation | Regression |
| Verify back navigation | Regression |
| Verify valid Wi-Fi search | Data-driven / Positive |
| Verify valid Bluetooth search | Data-driven / Positive |
| Verify valid Display search | Data-driven / Positive |
| Verify invalid search query | Data-driven / Negative |
| Verify nonexistent setting search | Data-driven / Negative |
| Verify search input functionality | Regression |

### Execution Summary

| Execution Type | Result |
| --- | --- |
| Local sequential execution | 12/12 passed in 121.40 seconds; no warnings |
| Local parallel execution | 12/12 passed in 69.56 seconds; no warnings shown |
| Parallel failure diagnostics | Verified |
| Invalid worker count validation | Verified |
| Application diagnostics | Verified |
| Android Logcat diagnostics | Verified locally |
| Parallel CI workflow #15 | 12/12 passed across two shards |
| CI SDK action upgrade | Successful run; no warnings shown |
| Live Pixel Launcher ANR recovery | Targeted verification pending |

## Design Principles

- Separation of concerns
- Don't Repeat Yourself (DRY)
- Reusable components
- Maintainable test scripts
- Configuration-driven execution
- Independent test execution
- Centralised driver management
- Centralised capabilities management
- Separation of test data from test logic
- Scalable test execution
- Automated test execution
- Test failure traceability
- Parallel execution isolation
- Environment portability

## Continuous Integration (CI)

The framework integrates with GitHub Actions to automate
Android mobile test execution in a continuous integration
environment.

The workflow configuration is located at:

```text
.github/workflows/mobile-tests.yml
```

### Workflow Triggers

The pipeline is configured to run:

- On pushes to the main branch
- On pull requests targeting the main branch
- Through manual workflow execution

### CI Pipeline Stages

The CI pipeline includes:

- Repository checkout
- Python environment configuration
- Java environment configuration
- Node.js environment configuration
- Python dependency installation
- Appium server installation and configuration
- UiAutomator2 driver installation
- Android emulator provisioning
- Automated mobile test execution
- HTML report generation
- Test artifact publishing
- Environment cleanup

### CI Execution Flow

```text
Git Push / Pull Request / Manual Trigger
                |
                v
        GitHub Actions
                |
                v
       Configure Environment
                |
                v
       Install Dependencies
                |
                v
       Start Appium Server
                |
                v
       Start Android Emulator
                |
                v
       Execute Pytest Tests
                |
                v
       Generate Test Reports
                |
                v
       Upload Test Artifacts
                |
                v
       Publish Workflow Status
```

### CI Execution Strategy

Two workflows are available:

| Workflow | Execution | Trigger |
| --- | --- | --- |
| `mobile-tests.yml` | Single emulator, sequential | Push, pull request, manual |
| `mobile-tests-parallel.yml` | Two independent matrix runners | Manual |

The parallel workflow uses `matrix.shard: [0, 1]`, `max-parallel: 2`
and `fail-fast: false`. Each runner provisions its own Android 14 (API 34)
Google APIs x86_64 emulator, Appium server and test environment. Because
runners are isolated, both can use emulator-5554, Appium port 4723 and
UiAutomator2 system port 8200 without conflicting.

```text
GitHub Actions matrix
  |-- Runner 0: emulator + Appium + shard 0 -> report-shard-0.html
  |-- Runner 1: emulator + Appium + shard 1 -> report-shard-1.html
```

Unlike local Pytest-xdist execution, CI sharding distributes tests between
independent machines. The `utils.test_sharding` utility selects the assigned
subset of collected tests. Workflow #15 confirmed six distinct tests per
shard, covering all 12 tests without overlap.

### Parallel CI Environment and Readiness

- Android SDK setup: `android-actions/setup-android@v4.0.4`
- Android API 34, Google APIs x86_64, Pixel 7 profile
- 4096 MB emulator RAM, two emulator CPU cores
- KVM acceleration and headless emulator execution
- ADB authentication and bounded boot readiness checks
- Disabled Android animation scales
- Appium server status polling
- Settings search readiness validation before test execution
- Emulator and runner diagnostics, artifact upload and cleanup

The SDK action was upgraded from v3 to v4.0.4 to address the Node.js 20
deprecation annotation. Workflow #15 succeeded without visible annotations.

### Running the Parallel CI Workflow

Open [Mobile Automation Tests - Parallel](https://github.com/Robert12222/mobile-automation-framework/actions/workflows/mobile-tests-parallel.yml),
select **Run workflow**, choose `main`, and start the workflow.
Use **Re-run all jobs** to repeat the same commit; use a new workflow run
to test newly pushed changes.

To exercise the sharding utility locally with a running emulator and Appium:

```powershell
python -m utils.test_sharding --shard-index 0 --total-shards 2 -v --html=reports/report-shard-0.html --self-contained-html
python -m utils.test_sharding --shard-index 1 --total-shards 2 -v --html=reports/report-shard-1.html --self-contained-html
```

These commands run one after the other locally; the CI matrix runs them
on separate runners concurrently.

### Validated CI Results (9 December 2026)

Workflow #15, commit `28920dd`:

| Metric | Shard 0 | Shard 1 |
| --- | --- | --- |
| Tests selected | 6 | 6 |
| Tests passed | 6 | 6 |
| Tests deselected | 6 | 6 |
| Pytest duration | 54.94 seconds | 46.92 seconds |
| Full job duration | 5m 46s | 3m 50s |

Overall: 12/12 passed, 100% pass rate, two artifacts, full workflow duration
5m 50s. Deselection is intentional. The shard test durations exclude setup,
boot and readiness checks and are not equivalent to full workflow duration.

Earlier workflow #14 completed successfully on attempts 1, 3, 4, 5 and 6;
attempt 2 was cancelled. These repeated successes provide stability evidence,
not a guarantee against future intermittent failures.

### CI Reports and Artifacts

Each matrix job publishes its own artifact:

- `mobile-parallel-test-results-shard-0`
- `mobile-parallel-test-results-shard-1`

Artifacts include the shard HTML report, available failure screenshots,
readiness diagnostics, emulator logs, runner resource information and Appium
server log. Retention is configured for 14 days. The reports are separate;
there is no merged CI HTML report currently documented.

## Project Roadmap

- Expand Android regression coverage.
- Introduce a dedicated mobile demo application and user journeys.
- Add login and registration automation.
- Add API automation using Python Requests.
- Combine API and mobile UI validation.
- Extend the architecture for Android and iOS.
- Establish iOS execution support using a suitable macOS or remote environment.
- Independently validate live ANR recovery and CI failure-triggered diagnostics.

The current implementation supports Android. API and iOS support are planned,
not implemented features.
