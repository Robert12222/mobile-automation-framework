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

    # Page actions
    def open_settings(self):
        self.driver.activate_app(Settings.APP_PACKAGE)

    def is_search_displayed(self):
        return self.is_displayed(self.SEARCH_SETTINGS)

    def get_search_text(self):
        return self.get_text(self.SEARCH_SETTINGS)

    def open_network_and_internet(self):
        self.click(self.NETWORK_AND_INTERNET)

    def is_internet_displayed(self):
        return self.is_displayed(self.INTERNET)