
import time
from pathlib import Path

from selenium.common.exceptions import (
    TimeoutException,
    StaleElementReferenceException,
    NoSuchElementException
)

from config.settings import Settings
from drivers.driver_factory import DriverFactory
from pages.settings_page import SettingsPage
from utils.logger import get_logger


logger = get_logger("SearchReadiness")

READINESS_TIMEOUT = 180
RETRY_INTERVAL = 5

SEARCH_QUERIES = [
    "Wi-Fi",
    "Bluetooth",
    "Display"
]


def capture_diagnostics(driver, device_udid, label):

    diagnostics_dir = Path("reports")
    diagnostics_dir.mkdir(parents=True, exist_ok=True)

    filename = f"{device_udid}-search-readiness-{label}"

    try:

        driver.save_screenshot(
            str(diagnostics_dir / f"{filename}.png")
        )

    except Exception:

        logger.exception("Failed to capture screenshot")

    try:

        (diagnostics_dir / f"{filename}.xml").write_text(
            driver.page_source,
            encoding="utf-8"
        )

    except Exception:

        logger.exception("Failed to capture XML page source")


def verify_search_readiness(device_udid, system_port):

    logger.info(
        f"Checking Settings search readiness on {device_udid}"
    )

    driver = DriverFactory.create_driver(
        device_udid=device_udid,
        system_port=system_port
    )

    page = SettingsPage(driver)

    deadline = time.monotonic() + READINESS_TIMEOUT

    attempt = 0

    pending_queries = SEARCH_QUERIES.copy()

    try:

        while pending_queries and time.monotonic() < deadline:

            attempt += 1

            logger.info(
                f"{device_udid}: Readiness attempt {attempt}"
            )

            for query in pending_queries.copy():

                if time.monotonic() >= deadline:
                    break

                try:

                    logger.info(
                        f"{device_udid}: Checking search for {query}"
                    )

                    # Start each search from a known application state
                    page.open_settings()

                    page.open_search()

                    page.search_for(query)

                    if not page.is_search_result_displayed(query):

                        logger.warning(
                            f"{device_udid}: Search result for "
                            f"{query} is not available yet"
                        )

                        capture_diagnostics(
                            driver,
                            device_udid,
                            f"attempt-{attempt}-{query}"
                        )

                        continue

                    pending_queries.remove(query)

                    logger.info(
                        f"{device_udid}: Search result verified: {query}"
                    )

                except (
                    TimeoutException,
                    StaleElementReferenceException,
                    NoSuchElementException
                ) as error:

                    logger.warning(
                        f"{device_udid}: Search attempt failed "
                        f"for {query}: {error}"
                    )

                    capture_diagnostics(
                        driver,
                        device_udid,
                        f"attempt-{attempt}-{query}-error"
                    )

            if not pending_queries:

                logger.info(
                    f"{device_udid}: All Settings search "
                    "readiness checks passed"
                )

                return

            logger.warning(
                f"{device_udid}: Pending searches: {pending_queries}"
            )

            remaining_time = deadline - time.monotonic()

            if remaining_time > 0:

                time.sleep(
                    min(RETRY_INTERVAL, remaining_time)
                )

        raise TimeoutException(
            f"Settings search did not become ready on "
            f"{device_udid}. "
            f"Unverified searches: {pending_queries}"
        )

    except Exception:

        capture_diagnostics(
            driver,
            device_udid,
            "final-failure"
        )

        raise

    finally:

        driver.quit()

        logger.info(
            f"{device_udid}: Readiness Appium session closed"
        )


def main():

    if not Settings.DEVICE_UDIDS:

        raise RuntimeError(
            "No devices configured in DEVICE_UDIDS"
        )

    failed_devices = []

    for index, device_udid in enumerate(Settings.DEVICE_UDIDS):

        system_port = Settings.SYSTEM_PORT + index

        try:

            verify_search_readiness(
                device_udid,
                system_port
            )

        except Exception:

            failed_devices.append(device_udid)

            logger.exception(
                f"Search readiness failed on {device_udid}"
            )

    if failed_devices:

        raise RuntimeError(
            f"Search readiness failed on devices: {failed_devices}"
        )

    logger.info(
        "All configured devices passed Settings search readiness"
    )


if __name__ == "__main__":

    main()