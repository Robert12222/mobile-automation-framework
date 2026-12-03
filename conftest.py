import pytest
import pytest_html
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

        if driver is not None:

            try:
                screenshot_dir = Path("screenshots")

                screenshot_dir.mkdir(
                    parents=True,
                    exist_ok=True
                )

                timestamp = datetime.now().strftime(
                    "%Y%m%d_%H%M%S_%f"
                )

                screenshot_path = screenshot_dir / (
                    f"{item.name}_{timestamp}.png"
                )

                # Save screenshot locally
                if driver.save_screenshot(str(screenshot_path)):
                    logger.info(
                        f"Failure screenshot saved: {screenshot_path}"
                    )
                else:
                    logger.warning("Screenshot could not be saved")

                # Embed screenshot into HTML report
                screenshot_base64 = driver.get_screenshot_as_base64()

                extras = getattr(report, "extras", [])

                extras.append(
                    pytest_html.extras.png(
                        screenshot_base64,
                        name="Failure Screenshot"
                    )
                )

                report.extras = extras

                logger.info(
                    "Failure screenshot embedded into HTML report"
                )

            except Exception:
                logger.exception("Failed to capture screenshot")