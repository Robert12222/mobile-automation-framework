from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from config.settings import Settings


class SettingsPage(BasePage):

    # Element locators
    SEARCH_SETTINGS = (
        AppiumBy.ID,
        "com.android.settings:id/search_action_bar_title"
    )

    NETWORK_AND_INTERNET = (
        AppiumBy.XPATH,
        '//*[@text="Network & internet"]'
    )

    INTERNET = (
        AppiumBy.XPATH,
        '//*[@text="Internet"]'
    )

    CONNECTED_DEVICES = (
        AppiumBy.XPATH,
        '//*[@text="Connected devices"]'
    )

    PAIR_NEW_DEVICE = (
        AppiumBy.XPATH,
        '//*[@text="Pair new device"]'
    )

    APPS = (
        AppiumBy.XPATH,
        '//*[@text="Apps"]'
    )

    DEFAULT_APPS = (
        AppiumBy.XPATH,
        '//*[@text="Default apps"]'
    )

    DISPLAY = (
        AppiumBy.XPATH,
        '//*[@text="Display"]'
    )

    BRIGHTNESS_LEVEL = (
        AppiumBy.XPATH,
        '//*[@text="Brightness level"]'
    )

    # Page actions
    def open_settings(self):
        self.logger.info("Restarting Settings application")

        self.driver.terminate_app(Settings.APP_PACKAGE)
        self.driver.activate_app(Settings.APP_PACKAGE)

        self.find_element(self.SEARCH_SETTINGS)

        self.logger.info("Main Settings screen is ready")

    def is_search_displayed(self):
        return self.is_displayed(self.SEARCH_SETTINGS)

    def get_search_text(self):
        return self.get_text(self.SEARCH_SETTINGS)

    def open_network_and_internet(self):
        self.click(self.NETWORK_AND_INTERNET)

    def is_internet_displayed(self):
        return self.is_displayed(self.INTERNET)

    def open_connected_devices(self):
        self.click(self.CONNECTED_DEVICES)

    def is_pair_new_device_displayed(self):
        return self.is_displayed(self.PAIR_NEW_DEVICE)

    def open_apps(self):
        self.click(self.APPS)

    def is_default_apps_displayed(self):
        return self.is_displayed(self.DEFAULT_APPS)

    def open_display(self):
        self.scroll_to_text("Display")
        self.click(self.DISPLAY)

    def is_brightness_level_displayed(self):
        return self.is_displayed(self.BRIGHTNESS_LEVEL)

    def navigate_back(self):
        self.driver.back()