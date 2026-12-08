
import time
from pathlib import Path

from selenium.common.exceptions import (
    TimeoutException,
    StaleElementReferenceException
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

    try:

        page.open_settings()
        page.open_search()

        while time.monotonic() < deadline:

            try:

                all_results_available = True

                for query in SEARCH_QUERIES:

                    logger.info(
                        f"{device_udid}: Checking search for {query}"
                    )

                    page.search_for(query)

                    if not page.is_search_result_displayed(query):

                        all_results_available = False

                        logger.warning(
                            f"{device_udid}: Search result for "
                            f"{query} is not available yet"
                        )

                        break

                if all_results_available:

                    logger.info(
                        f"{device_udid}: Settings search is ready"
                    )

                    return

            except (
                TimeoutException,
                StaleElementReferenceException
            ) as error:

                logger.warning(
                    f"{device_udid}: Search readiness retry: {error}"
                )

            time.sleep(RETRY_INTERVAL)

        raise TimeoutException(
            f"Settings search did not become ready on "
            f"{device_udid} within the readiness timeout"
        )

    except Exception:

        diagnostics_dir = Path("reports")
        diagnostics_dir.mkdir(parents=True, exist_ok=True)

        try:

            driver.save_screenshot(
                str(
                    diagnostics_dir /
                    f"{device_udid}-search-readiness.png"
                )
            )

            (
                diagnostics_dir /
                f"{device_udid}-search-readiness.xml"
            ).write_text(
                driver.page_source,
                encoding="utf-8"
            )

        except Exception:

            logger.exception(
                "Failed to capture search readiness diagnostics"
            )

        raise

    finally:

        driver.quit()


def main():

    for index, device_udid in enumerate(Settings.DEVICE_UDIDS):

        system_port = Settings.SYSTEM_PORT + index

        verify_search_readiness(
            device_udid,
            system_port
        )

    logger.info(
        "All configured devices passed Settings search readiness"
    )


if __name__ == "__main__":

    main()
