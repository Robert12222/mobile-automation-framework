
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from config.settings import Settings


class SettingsPage(BasePage):

    # Navigation locators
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

    NAVIGATE_UP = (
        AppiumBy.ACCESSIBILITY_ID,
        "Navigate up"
    )

    # Cross-environment search locators
    # Supports local and GitHub Actions Android emulators
    SEARCH_INPUT = (
        AppiumBy.XPATH,
        '//*[@resource-id="android:id/search_src_text" '
        'or @class="android.widget.EditText"]'
    )

    CLEAR_SEARCH = (
        AppiumBy.XPATH,
        '//*[contains(@resource-id, ":id/open_search_view_clear_button") '
        'or contains(@resource-id, ":id/search_close_btn")]'
    )

    SEARCH_RESULTS_LIST = (
        AppiumBy.XPATH,
        '//*[contains(@resource-id, ":id/list_results")]'
    )

    NO_SEARCH_RESULTS = (
        AppiumBy.XPATH,
        '//*[contains(@resource-id, ":id/no_results_text") '
        'or (@class="android.widget.TextView" and @text="No results")]'
    )

    # Application lifecycle
    def open_settings(self):
        self.logger.info("Restarting Settings application")

        self.driver.terminate_app(Settings.APP_PACKAGE)
        self.driver.activate_app(Settings.APP_PACKAGE)

        self.find_element(self.SEARCH_SETTINGS)

        self.logger.info("Main Settings screen is ready")

    # Navigation actions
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
        self.logger.info("Navigating back to main Settings screen")

        self.click(self.NAVIGATE_UP)

        self.find_element(self.SEARCH_SETTINGS)

        self.logger.info("Returned to main Settings screen")

    def press_system_back(self):
        self.logger.info("Pressing Android system Back button")

        self.driver.back()

    # Search actions
    def open_search(self):
        self.click(self.SEARCH_SETTINGS)
        self.find_element(self.SEARCH_INPUT)

    def search_for(self, query):
        self.logger.info(f"Searching for: {query}")
        self.enter_text(self.SEARCH_INPUT, query)

    def is_search_input_displayed(self):
        return self.is_displayed(self.SEARCH_INPUT)

    def get_search_input_text(self):
        return self.get_text(self.SEARCH_INPUT)

    def clear_search(self):
        self.click(self.CLEAR_SEARCH)

    def is_search_results_displayed(self):
        return self.is_displayed(self.SEARCH_RESULTS_LIST)

    def is_search_result_displayed(self, result_text):
        locator = (
            AppiumBy.XPATH,
            f'//android.widget.TextView'
            f'[@resource-id="android:id/title" '
            f'and @text="{result_text}"]'
        )

        return self.is_displayed(locator)

    def is_no_results_displayed(self):
        return self.is_displayed(self.NO_SEARCH_RESULTS)

    def get_no_results_text(self):
        return self.get_text(self.NO_SEARCH_RESULTS)
