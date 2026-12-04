from utils.logger import get_logger
from appium import webdriver
from config.settings import Settings
from config.capabilities import get_android_capabilities


logger = get_logger("DriverFactory")


class DriverFactory:

    @staticmethod
    def create_driver(device_udid=None, system_port=None):

        logger.info("Configuring Android capabilities")

        # Configure Android capabilities
        options = get_android_capabilities(
            device_udid=device_udid,
            system_port=system_port
        )

        logger.info(f"Device UDID: {options.udid}")
        logger.info(f"System port: {options.system_port}")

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