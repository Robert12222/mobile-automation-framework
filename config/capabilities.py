from appium.options.android import UiAutomator2Options
from config.settings import Settings


def get_android_capabilities(device_udid=None, system_port=None):

    options = UiAutomator2Options()

    # Platform configuration
    options.platform_name = Settings.PLATFORM_NAME
    options.automation_name = Settings.AUTOMATION_NAME

    # Device configuration
    options.device_name = Settings.DEVICE_NAME
    options.udid = (
        device_udid if device_udid is not None
        else Settings.DEVICE_UDID
    )
    options.platform_version = Settings.PLATFORM_VERSION

    # Application configuration
    options.app_package = Settings.APP_PACKAGE
    options.app_activity = Settings.APP_ACTIVITY

    # Session configuration
    options.no_reset = Settings.NO_RESET

    # Parallel execution configuration
    options.system_port = (
        system_port if system_port is not None
        else Settings.SYSTEM_PORT
    )

    return options