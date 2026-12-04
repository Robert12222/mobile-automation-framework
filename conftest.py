import pytest
import pytest_html
import re
import subprocess
from pathlib import Path
from datetime import datetime
from drivers.driver_factory import DriverFactory
from config.settings import Settings
from utils.logger import get_logger


logger = get_logger("TestLifecycle")


# Validate parallel execution configuration
def pytest_configure(config):

    worker_count = config.getoption("numprocesses", default=0)

    if isinstance(worker_count, int) and worker_count > 0:

        if worker_count > len(Settings.DEVICE_UDIDS):
            raise pytest.UsageError(
                f"Requested {worker_count} workers, but only "
                f"{len(Settings.DEVICE_UDIDS)} devices are configured."
            )

        if len(Settings.DEVICE_UDIDS) != len(set(Settings.DEVICE_UDIDS)):
            raise pytest.UsageError(
                "Duplicate device UDIDs detected in DEVICE_UDIDS."
            )


# Dynamic device allocation
def get_device_config(worker_id):

    # Sequential execution
    if worker_id == "master":

        return Settings.DEVICE_UDID, Settings.SYSTEM_PORT

    # Parallel execution
    worker_index = int(worker_id.replace("gw", ""))

    if worker_index >= len(Settings.DEVICE_UDIDS):

        pytest.fail(
            f"No device configured for worker: {worker_id}. "
            f"Available devices: {Settings.DEVICE_UDIDS}"
        )

    device_udid = Settings.DEVICE_UDIDS[worker_index]

    system_port = Settings.SYSTEM_PORT + worker_index

    return device_udid, system_port


# Capture Android Logcat logs
def capture_logcat(device_udid, logcat_path):

    logger.info(
        f"Capturing Android Logcat for device: {device_udid}"
    )

    result = subprocess.run(
        [
            "adb",
            "-s",
            device_udid,
            "logcat",
            "-d",
            "-v",
            "threadtime",
            "-t",
            "3000"
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=30,
        check=True
    )

    logcat_path.write_text(
        result.stdout,
        encoding="utf-8"
    )

    logger.info(
        f"Android Logcat saved: {logcat_path}"
    )

    return result.stdout


@pytest.fixture
def driver(request, worker_id):

    logger.info(f"Starting test: {request.node.name}")
    logger.info(f"Pytest worker: {worker_id}")

    # Assign device and system port dynamically
    device_udid, system_port = get_device_config(worker_id)

    logger.info(f"Assigned device: {device_udid}")
    logger.info(f"Assigned system port: {system_port}")

    driver = DriverFactory.create_driver(
        device_udid=device_udid,
        system_port=system_port
    )

    try:
        yield driver

    finally:
        logger.info(
            f"Closing Appium session for worker: {worker_id}"
        )

        driver.quit()

        logger.info(
            f"Test teardown completed: {request.node.name}"
        )


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver is None:
            return

        worker_id = item.funcargs.get("worker_id", "master")

        screenshot_dir = Path("screenshots")

        screenshot_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        test_name = re.sub(
            r"[^a-zA-Z0-9_\-]", "_", item.name
        )

        filename = f"{worker_id}_{test_name}_{timestamp}"

        screenshot_path = screenshot_dir / f"{filename}.png"
        xml_path = screenshot_dir / f"{filename}.xml"
        diagnostics_path = screenshot_dir / f"{filename}.txt"
        logcat_path = screenshot_dir / f"{filename}_logcat.txt"

        extras = getattr(report, "extras", [])

        # Capture failure screenshot
        try:
            if driver.save_screenshot(str(screenshot_path)):
                logger.info(
                    f"Failure screenshot saved: {screenshot_path}"
                )
            else:
                logger.warning("Screenshot could not be saved")

            screenshot_base64 = driver.get_screenshot_as_base64()

            extras.append(
                pytest_html.extras.png(
                    screenshot_base64,
                    name="Failure Screenshot"
                )
            )

            logger.info(
                "Failure screenshot embedded into HTML report"
            )

        except Exception:
            logger.exception("Failed to capture screenshot")

        # Capture XML page source
        try:
            page_source = driver.page_source

            xml_path.write_text(
                page_source,
                encoding="utf-8"
            )

            logger.info(
                f"XML page source saved: {xml_path}"
            )

        except Exception:
            logger.exception("Failed to capture XML page source")

        # Capture application diagnostics
        try:
            current_package = driver.current_package
            current_activity = driver.current_activity

            device_udid, system_port = get_device_config(worker_id)

            diagnostics = (
                f"Test: {item.name}\n"
                f"Timestamp: {timestamp}\n"
                f"Worker ID: {worker_id}\n"
                f"Device UDID: {device_udid}\n"
                f"System port: {system_port}\n"
                f"Session ID: {driver.session_id}\n"
                f"Current package: {current_package}\n"
                f"Current activity: {current_activity}\n"
            )

            diagnostics_path.write_text(
                diagnostics,
                encoding="utf-8"
            )

            extras.append(
                pytest_html.extras.text(
                    diagnostics,
                    name="Application Diagnostics"
                )
            )

            logger.info(
                f"Current package: {current_package}"
            )

            logger.info(
                f"Current activity: {current_activity}"
            )

            logger.info(
                f"Application diagnostics saved: {diagnostics_path}"
            )

        except Exception:
            logger.exception(
                "Failed to capture application diagnostics"
            )

        # Capture Android Logcat
        try:
            device_udid, _ = get_device_config(worker_id)

            logcat_output = capture_logcat(
                device_udid,
                logcat_path
            )

            if logcat_output.strip():

                # Include recent logs in the HTML report
                logcat_preview = "\n".join(
                    logcat_output.splitlines()[-200:]
                )

                extras.append(
                    pytest_html.extras.text(
                        logcat_preview,
                        name="Android Logcat - Last 200 Lines"
                    )
                )

                logger.info(
                    "Android Logcat attached to HTML report"
                )

            else:
                logger.warning(
                    f"No Logcat output returned for {device_udid}"
                )

        except subprocess.TimeoutExpired:
            logger.exception(
                "Android Logcat capture timed out"
            )

        except subprocess.CalledProcessError as error:
            logger.error(
                f"ADB Logcat command failed: {error.stderr}"
            )

        except FileNotFoundError:
            logger.exception(
                "ADB executable not found. Check Android SDK PATH."
            )

        except Exception:
            logger.exception(
                "Failed to capture Android Logcat"
            )

        report.extras = extras