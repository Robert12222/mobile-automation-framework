# Mobile Automation Framework

A modular mobile test automation framework built using Python,
Appium, Selenium and Pytest.

The framework is designed with maintainability, scalability,
reusability and separation of concerns in mind.

Currently supports Android application testing using the
UiAutomator2 driver.

## Technology Stack

- Python
- Appium
- UiAutomator2
- Selenium WebDriver
- Pytest
- Pytest HTML
- Python Dotenv
- Android Studio
- Android Emulator
- Git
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

## Project Structure

```text
MobileAutomation/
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

The reports and screenshots directories are generated locally
and excluded from version control.

## Prerequisites

Ensure the following are installed and configured:

- Python
- Node.js and npm
- Java Development Kit (JDK)
- Android Studio and Android SDK
- Android Emulator
- Appium Server
- Appium UiAutomator2 Driver
- Git

## Installation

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

## Environment Configuration

Create a local environment configuration file:

```powershell
Copy-Item .env.example .env
```

Update the environment variables to match your device,
application and Appium server configuration.

The .env file is excluded from Git version control.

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

## Failure Handling

When a test fails during execution, the framework automatically
captures a screenshot before closing the Appium session.

Screenshots are saved in the screenshots directory and
attached to the HTML test report when capture succeeds.

## Current Test Coverage

| Test Scenario | Test Type |
| --- | --- |
| Verify Settings search is displayed | Smoke / Regression |
| Verify Network and Internet navigation | Regression |

## Design Principles

- Separation of concerns
- Don't Repeat Yourself (DRY)
- Reusable components
- Maintainable test scripts
- Configuration-driven execution
- Independent test execution
- Centralised driver management

## Future Enhancements

- CI/CD pipeline integration
- GitHub Actions
- Cross-platform Android and iOS support
- Parallel test execution
- Data-driven testing
- Additional gesture utilities
- Expanded mobile test coverage
- Cloud device testing integration
- Enhanced reporting

## Author

Developed as a mobile automation framework project
demonstrating modern software quality engineering practices.