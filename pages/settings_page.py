
from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.applicationstate import ApplicationState
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    WebDriverException,
    NoSuchElementException,
    StaleElementReferenceException
)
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
    def wait_for_app_foreground(self):

        self.logger.info(
            f"Waiting for application foreground: {Settings.APP_PACKAGE}"
        )

        try:
            WebDriverWait(
                self.driver,
                Settings.EXPLICIT_WAIT,
                poll_frequency=0.5
            ).until(
                lambda driver: driver.query_app_state(
                    Settings.APP_PACKAGE
                ) == ApplicationState.RUNNING_IN_FOREGROUND
            )

        except TimeoutException as error:

            message = (
                f"Application '{Settings.APP_PACKAGE}' "
                f"did not enter the foreground within "
                f"{Settings.EXPLICIT_WAIT} seconds."
            )

            self.logger.error(message)

            raise TimeoutException(message) from error

        self.logger.info(
            "Application is running in the foreground"
        )

    # Application readiness with Pixel Launcher ANR recovery
    def wait_for_settings_ready(self):

        self.logger.info("Waiting for main Settings screen")

        recovery_attempted = False

        def settings_screen_ready(driver):

            nonlocal recovery_attempted

            try:

                # Recover once from the known launcher ANR
                if not recovery_attempted:

                    if self.recover_pixel_launcher_anr():

                        recovery_attempted = True

                        self.logger.warning(
                            "Pixel Launcher ANR recovered. "
                            "Reactivating Settings application."
                        )

                        driver.activate_app(Settings.APP_PACKAGE)

                        return False

                return EC.visibility_of_element_located(
                    self.SEARCH_SETTINGS
                )(driver)

            except (
                NoSuchElementException,
                StaleElementReferenceException
            ):
                return False

            except WebDriverException as error:

                # Handle only the known transient accessibility error
                if (
                    "waiting for the root AccessibilityNodeInfo"
                    in str(error)
                ):

                    self.logger.warning(
                        "Android accessibility hierarchy is "
                        "temporarily unavailable. Retrying readiness check."
                    )

                    return False

                # Unexpected WebDriver errors must not be suppressed
                raise

        try:

            WebDriverWait(
                self.driver,
                Settings.EXPLICIT_WAIT,
                poll_frequency=0.5
            ).until(settings_screen_ready)

        except TimeoutException as error:

            message = (
                "Main Settings screen did not become ready "
                f"within the configured {Settings.EXPLICIT_WAIT}-second "
                "explicit wait."
            )

            self.logger.error(message)

            raise TimeoutException(message) from error

        self.logger.info("Main Settings screen is ready")

    # Restart and initialise Settings
    def open_settings(self):

        self.logger.info("Restarting Settings application")

        self.driver.terminate_app(Settings.APP_PACKAGE)

        self.logger.info("Activating Settings application")

        self.driver.activate_app(Settings.APP_PACKAGE)

        self.wait_for_app_foreground()
        self.wait_for_settings_ready()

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

        self.logger.info(
            "Navigating back to main Settings screen"
        )

        self.click(self.NAVIGATE_UP)

        self.wait_for_settings_ready()

        self.logger.info("Returned to main Settings screen")

    def press_system_back(self):

        self.logger.info("Pressing Android system Back button")

        self.driver.back()

    # Search actions
    def open_search(self):

        self.logger.info("Opening Settings search")

        self.click(self.SEARCH_SETTINGS)

        self.wait_for_visibility(self.SEARCH_INPUT)

        self.logger.info("Search input is ready")

    def search_for(self, query):

        self.logger.info(f"Searching for: {query}")

        self.enter_text(self.SEARCH_INPUT, query)

        self._wait_for(
            lambda driver: driver.find_element(
                *self.SEARCH_INPUT
            ).text == query,
            self.SEARCH_INPUT,
            "waiting for search input to match query"
        )

        self.logger.info(
            f"Search query entered successfully: {query}"
        )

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
