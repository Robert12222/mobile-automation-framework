from appium.options.android import UiAutomator2Options


def get_android_capabilities():

    options = UiAutomator2Options()

    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = "Pixel 7 Pro"
    options.udid = "emulator-5554"
    options.platform_version = "14"
    options.app_package = "com.android.settings"
    options.app_activity = ".Settings"
    options.no_reset = True

    return options