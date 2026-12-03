import pytest
import pytest_html
import re
from pathlib import Path
from datetime import datetime
from drivers.driver_factory import DriverFactory
from utils.logger import get_logger


logger = get_logger("TestLifecycle")


@pytest.fixture
def driver(request):

    logger.info(f"Starting test: {request.node.name}")

    driver = DriverFactory.create_driver()

    try:
        yield driver

    finally:
        logger.info("Closing Appium session")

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

        filename = f"{test_name}_{timestamp}"

        screenshot_path = screenshot_dir / f"{filename}.png"
        xml_path = screenshot_dir / f"{filename}.xml"
        diagnostics_path = screenshot_dir / f"{filename}.txt"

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

            diagnostics = (
                f"Test: {item.name}\n"
                f"Timestamp: {timestamp}\n"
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

        report.extras = extras