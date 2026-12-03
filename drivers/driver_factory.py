from utils.logger import get_logger
from appium import webdriver
from appium.options.android import UiAutomator2Options
from config.settings import Settings


logger = get_logger("DriverFactory")


class DriverFactory:

    @staticmethod
    def create_driver():

        logger.info("Configuring Android capabilities")

        # Configure Android capabilities
        options = UiAutomator2Options()

        options.platform_name = Settings.PLATFORM_NAME
        options.automation_name = Settings.AUTOMATION_NAME
        options.device_name = Settings.DEVICE_NAME
        options.udid = Settings.DEVICE_UDID
        options.platform_version = Settings.PLATFORM_VERSION

        options.app_package = Settings.APP_PACKAGE
        options.app_activity = Settings.APP_ACTIVITY
        options.no_reset = Settings.NO_RESET

        logger.info(
            f"Connecting to Appium server: {Settings.APPIUM_SERVER_URL}"
        )

        # Establish Appium session
        driver = webdriver.Remote(
            Settings.APPIUM_SERVER_URL,
            options=options
        )

        logger.info(
            f"Appium session created successfully: {driver.session_id}"
        )

        return driver