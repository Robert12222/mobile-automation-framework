# Mobile Automation Framework

[![Mobile Automation Tests](https://github.com/Robert12222/mobile-automation-framework/actions/workflows/mobile-tests.yml/badge.svg?branch=main)](https://github.com/Robert12222/mobile-automation-framework/actions/workflows/mobile-tests.yml)

A modular mobile test automation framework built using Python,
Appium, Selenium and Pytest.

The framework is designed with maintainability, scalability,
reusability and separation of concerns in mind.

Currently supports Android application testing using the
UiAutomator2 driver, with automated test execution through
GitHub Actions.

## Technology Stack

- Python
- Appium
- UiAutomator2
- Selenium WebDriver
- Pytest
- Pytest HTML
- Python Dotenv
- Android Studio
- Android SDK
- Android Emulator
- Git
- GitHub
- GitHub Actions
- YAML
- Visual Studio Code

## Framework Features

- Page Object Model (POM)
- Driver Factory design pattern
- Reusable BasePage methods
- Centralised environment configuration
- Explicit waits
- Pytest fixtures
- Automated test setup and teardown
- Smoke and regression test execution
- Centralised logging
- Automatic screenshots on test failure
- HTML test reporting
- Embedded failure screenshots
- Dependency management
- Git version control
- Continuous integration using GitHub Actions
- Automated Android emulator provisioning in CI
- Automated test execution on pushes and pull requests
- Manual CI workflow execution
- CI test artifact publishing
- GitHub Actions workflow status badge

## Project Structure

```text
MobileAutomation/
|
|-- .github/
|   |-- workflows/
|       |-- mobile-tests.yml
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
|-- utils/
|   |-- __init__.py
|   |-- logger.py
|
|-- reports/
|-- screenshots/
|
|-- .env.example
|-- .gitignore
|-- conftest.py
|-- pytest.ini
|-- requirements.txt
|-- README.md
```

The reports and screenshots directories are generated during
test execution as required and excluded from version control.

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

Install Appium if it is not already installed:

```powershell
npm install -g appium
```

Install the UiAutomator2 driver if required:

```powershell
appium driver install uiautomator2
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

The .env file is excluded from Git version control.

The .env.example file provides a reusable configuration
template for setting up the framework in different environments.

## Starting the Test Environment

Start the Android emulator.

Verify the device connection:

```powershell
adb devices
```

Start the Appium server in a separate terminal:

```powershell
appium
```

Verify that the Appium server is running by accessing:

```text
http://127.0.0.1:4723/status
```

## Running Tests

### Run All Tests

```powershell
python -m pytest -v
```

### Run Smoke Tests

```powershell
python -m pytest -m smoke -v
```

### Run Regression Tests

```powershell
python -m pytest -m regression -v
```

### Run Mobile Tests

```powershell
python -m pytest -m mobile -v
```

### Run a Specific Test File

```powershell
python -m pytest tests/test_settings.py -v
```

### Run Tests with Live Logging

```powershell
python -m pytest -v -s
```

## Test Reporting

Generate a self-contained HTML report:

```powershell
python -m pytest -v --html=reports/report.html --self-contained-html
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

## Logging

The framework uses Python's logging module to provide
visibility into test execution.

Logging includes:

- Test lifecycle events
- Appium session creation
- Element identification
- Element interactions
- Test teardown
- Screenshot capture
- Error information

Centralised logging improves debugging, traceability
and investigation of test failures.

## Failure Handling

When a test fails during its execution phase, the framework
automatically attempts to capture a screenshot before
closing the Appium session.

Screenshots are saved in the screenshots directory and
attached to the HTML test report when capture succeeds.

Screenshot capture errors are logged to support
failure investigation.

## Current Test Coverage

| Test Scenario | Test Type |
| --- | --- |
| Verify Settings search is displayed | Smoke / Regression |
| Verify Network and Internet navigation | Regression |

Both test scenarios have been successfully executed locally
and through the GitHub Actions CI pipeline.

## Design Principles

- Separation of concerns
- Don't Repeat Yourself (DRY)
- Reusable components
- Maintainable test scripts
- Configuration-driven execution
- Independent test execution
- Centralised driver management
- Automated test execution
- Test failure traceability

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

### CI Test Artifacts

Test reports and available failure screenshots can be
downloaded from the GitHub Actions workflow artifacts.

To access the artifacts:

1. Open the GitHub repository.
2. Select the Actions tab.
3. Select a workflow execution.
4. Navigate to the Artifacts section.
5. Download the available test artifacts.

### Workflow Status

The workflow status badge at the top of this README
displays the latest CI execution status for the main branch.

View workflow executions:

[GitHub Actions](https://github.com/Robert12222/mobile-automation-framework/actions)

## Future Enhancements

- Cross-platform Android and iOS support
- Parallel test execution
- Data-driven testing
- Parameterised test scenarios
- Additional gesture utilities
- Expanded mobile test coverage
- Cloud device testing integration
- Enhanced reporting
- Multi-device testing
- Multiple Android version testing
- Scheduled regression test execution
- Docker integration where appropriate
- API and mobile integration testing
- Automated code quality checks

## Author

Developed as a mobile automation framework project
demonstrating modern software quality engineering practices,
test automation architecture, mobile application testing
and continuous integration.
