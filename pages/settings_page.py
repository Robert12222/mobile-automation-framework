import xml.etree.ElementTree as ET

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

    # Cross-environment scrolling locators
    ABOUT_PHONE = (
        AppiumBy.XPATH,
        '//*[@resource-id="android:id/title" '
        'and (@text="About phone" '
        'or @text="About emulated device")]'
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

    # Scrolling actions
    SETTINGS_SCROLL_CONTAINER = (
        AppiumBy.ID,
        "com.android.settings:id/main_content_scrollable_container"
    )
    SETTINGS_LIST_TITLES = (AppiumBy.ID, "android:id/title")

    def get_scroll_snapshot(self):
        previous = None
        consecutive = 0

        def stable_snapshot(driver):
            nonlocal previous, consecutive

            root = ET.fromstring(driver.page_source)
            container = next(
                (node for node in root.iter()
                 if node.get("resource-id") == self.SETTINGS_SCROLL_CONTAINER[1]),
                None
            )
            snapshot = tuple(
                (node.get("text"), node.get("bounds"))
                for node in container.iter()
                if node.get("resource-id") == self.SETTINGS_LIST_TITLES[1]
                and node.get("displayed") == "true"
                and node.get("text")
                and node.get("bounds")
            ) if container is not None else ()

            if not snapshot:
                previous = None
                consecutive = 0
                return False

            consecutive = consecutive + 1 if snapshot == previous else 1
            previous = snapshot
            return snapshot if consecutive >= 3 else False

        return WebDriverWait(
            self.driver, 20, poll_frequency=0.5
        ).until(stable_snapshot, "Settings content did not stabilise")

    def _scroll_observation(self, direction, percent=0.75):
        before = self.get_scroll_snapshot()
        can_scroll_more = self.scroll(
            direction=direction,
            percent=percent,
            container_locator=self.SETTINGS_SCROLL_CONTAINER
        )
        after = self.get_scroll_snapshot()
        movement = before != after
        self.logger.info(
            f"Scroll direction: {direction}. Appium can scroll further: "
            f"{can_scroll_more}. Actual movement detected: {movement}"
        )
        if movement:
            self.logger.debug(f"Before: {before}; After: {after}")
        return movement, can_scroll_more

    def scroll_with_verification(self, direction, percent=0.75):
        movement, _ = self._scroll_observation(direction, percent)
        return movement

    def scroll_down(self, percent=0.75):
        return self.scroll_with_verification("down", percent)

    def scroll_up(self, percent=0.75):
        return self.scroll_with_verification("up", percent)

    def is_network_and_internet_visible(self):
        return self._find_visible_element(self.NETWORK_AND_INTERNET) is not None

    def is_about_phone_visible(self):
        return self._find_visible_element(self.ABOUT_PHONE) is not None

    def scroll_to_about_phone(self, max_scrolls=15):
        if not isinstance(max_scrolls, int) or max_scrolls < 0:
            raise ValueError("max_scrolls must be a non-negative integer.")
        unchanged = 0
        for attempt in range(max_scrolls + 1):
            element = self._find_visible_element(self.ABOUT_PHONE)
            if element is not None:
                self.logger.info(f"Device information found: {element.text}")
                return element
            if attempt == max_scrolls or unchanged >= 2:
                break
            self.logger.info(f"Device information scroll attempt {attempt + 1}/{max_scrolls}")
            unchanged = 0 if self.scroll_down() else unchanged + 1
        raise NoSuchElementException(
            f"Could not locate device information within {max_scrolls} scroll attempts."
        )

    def scroll_to_edge(self, direction, max_scrolls=15):
        if direction not in ("up", "down"):
            raise ValueError("Direction must be 'up' or 'down'.")
        if not isinstance(max_scrolls, int) or max_scrolls < 1:
            raise ValueError("max_scrolls must be a positive integer.")
        unchanged = 0
        for attempt in range(1, max_scrolls + 1):
            self.logger.info(f"Scrolling {direction}: attempt {attempt}/{max_scrolls}")
            movement, can_scroll_more = self._scroll_observation(direction)
            if movement or can_scroll_more is not False:
                unchanged = 0
            else:
                unchanged += 1
                self.logger.info(f"Boundary confirmation: {unchanged}/2")
            if unchanged >= 2:
                self.logger.info(f"Confirmed Settings scroll boundary: {direction}")
                return True
        self.logger.warning(f"Scroll boundary not confirmed after {max_scrolls} attempts")
        return False

    def scroll_to_top(self, max_scrolls=15):
        return self.scroll_to_edge("up", max_scrolls)

    def scroll_to_bottom(self, max_scrolls=15):
        return self.scroll_to_edge("down", max_scrolls)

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
