
from config.settings import Settings
from utils.logger import get_logger
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    NoSuchElementException,
    TimeoutException,
    StaleElementReferenceException
)
from appium.webdriver.common.appiumby import AppiumBy


class BasePage:

    def __init__(self, driver):

        self.driver = driver
        self.timeout = Settings.EXPLICIT_WAIT

        self.wait = WebDriverWait(
            driver,
            self.timeout,
            poll_frequency=0.5,
            ignored_exceptions=(
                NoSuchElementException,
                StaleElementReferenceException
            )
        )

        self.logger = get_logger(self.__class__.__name__)

    # Recover from known Pixel Launcher ANR dialogue
    def recover_pixel_launcher_anr(self):

        anr_locator = (
            AppiumBy.XPATH,
            '//*[@text="Pixel Launcher isn\'t responding"]'
        )

        close_app_locator = (
            AppiumBy.XPATH,
            '//*[@resource-id="android:id/aerr_close" '
            'or @text="Close app"]'
        )

        anr_dialogue = self._find_visible_element(anr_locator)

        if anr_dialogue is None:
            return False

        self.logger.warning(
            "Pixel Launcher ANR dialogue detected"
        )

        # Confirm the known dialogue is still present
        if self._find_visible_element(anr_locator) is None:
            return False

        close_button = WebDriverWait(
            self.driver,
            5,
            poll_frequency=0.5
        ).until(
            EC.element_to_be_clickable(close_app_locator)
        )

        self.logger.warning(
            "Closing unresponsive Pixel Launcher"
        )

        close_button.click()

        WebDriverWait(
            self.driver,
            10,
            poll_frequency=0.5
        ).until(
            EC.invisibility_of_element_located(anr_locator)
        )

        self.logger.info(
            "Pixel Launcher ANR dialogue dismissed"
        )

        return True

    # Centralised explicit wait handling
    def _wait_for(self, condition, locator, operation):

        try:

            return self.wait.until(condition)

        except TimeoutException as error:

            message = (
                f"Timed out after {self.timeout} seconds "
                f"while {operation}. Locator: {locator}"
            )

            self.logger.error(message)

            raise TimeoutException(
                message,
                screen=error.screen,
                stacktrace=error.stacktrace
            ) from error

    # Wait for element presence
    def wait_for_presence(self, locator):

        self.logger.info(
            f"Waiting for element presence: {locator}"
        )

        return self._wait_for(
            EC.presence_of_element_located(locator),
            locator,
            "waiting for element presence"
        )

    # Wait for element visibility
    def wait_for_visibility(self, locator):

        self.logger.info(
            f"Waiting for element visibility: {locator}"
        )

        return self._wait_for(
            EC.visibility_of_element_located(locator),
            locator,
            "waiting for element visibility"
        )

    # Wait for element clickability
    def wait_for_clickable(self, locator):

        self.logger.info(
            f"Waiting for clickable element: {locator}"
        )

        return self._wait_for(
            EC.element_to_be_clickable(locator),
            locator,
            "waiting for element clickability"
        )

    # Wait for element invisibility
    def wait_for_invisibility(self, locator):

        self.logger.info(
            f"Waiting for element invisibility: {locator}"
        )

        return self._wait_for(
            EC.invisibility_of_element_located(locator),
            locator,
            "waiting for element invisibility"
        )

    # Find visible element
    def find_element(self, locator):

        self.logger.info(f"Finding element: {locator}")

        return self.wait_for_visibility(locator)

    # Click element
    def click(self, locator):

        self.logger.info(f"Clicking element: {locator}")

        element = self.wait_for_clickable(locator)

        try:

            element.click()

        except StaleElementReferenceException:

            self.logger.warning(
                f"Element became stale before click: {locator}. "
                "Locating element again."
            )

            self.wait_for_clickable(locator).click()

        self.logger.info(
            f"Element clicked successfully: {locator}"
        )

    # Retrieve element text
    def get_text(self, locator):

        self.logger.info(
            f"Getting text from: {locator}"
        )

        def read_text(driver):

            element = EC.visibility_of_element_located(
                locator
            )(driver)

            if not element:
                return False

            return (element.text,)

        result = self._wait_for(
            read_text,
            locator,
            "retrieving element text"
        )

        return result[0]

    # Check element visibility
    def is_displayed(self, locator):

        self.logger.info(
            f"Checking element visibility: {locator}"
        )

        try:

            self.wait_for_visibility(locator)

            return True

        except TimeoutException:

            self.logger.warning(
                f"Element was not displayed: {locator}"
            )

            return False

    # Check element presence
    def is_present(self, locator):

        self.logger.info(
            f"Checking element presence: {locator}"
        )

        try:

            self.wait_for_presence(locator)

            return True

        except TimeoutException:

            self.logger.warning(
                f"Element was not present: {locator}"
            )

            return False

    # Enter text into element
    def enter_text(self, locator, text):

        self.logger.info(
            f"Entering text into: {locator}"
        )

        element = self.find_element(locator)

        element.clear()
        element.send_keys(text)

        self.logger.info(
            f"Text entry completed: {locator}"
        )

    # Clear element text
    def clear_text(self, locator):

        self.logger.info(
            f"Clearing text from: {locator}"
        )

        self.find_element(locator).clear()

    # Retrieve element attribute
    def get_attribute(self, locator, attribute):

        self.logger.info(
            f"Getting attribute '{attribute}' from: {locator}"
        )

        return self.find_element(locator).get_attribute(
            attribute
        )

    # Scroll gesture with optional scrollable container
    def scroll(
        self,
        direction="down",
        percent=0.75,
        container_locator=None
    ):

        direction = direction.lower()

        valid_directions = (
            "up",
            "down",
            "left",
            "right"
        )

        if direction not in valid_directions:

            raise ValueError(
                f"Invalid scroll direction: {direction}. "
                f"Expected one of: {valid_directions}"
            )

        if not 0 < percent <= 1:

            raise ValueError(
                "Scroll percentage must be greater than "
                "0 and less than or equal to 1."
            )

        self.logger.info(
            f"Scrolling {direction}, percentage: {percent}"
        )

        gesture = {
            "direction": direction,
            "percent": percent
        }

        # Target a specific scrollable container when provided
        if container_locator is not None:

            container = self.wait_for_visibility(
                container_locator
            )

            gesture["elementId"] = container.id

            self.logger.info(
                f"Using scrollable container: {container_locator}"
            )

        else:

            # Preserve existing screen-based scrolling behaviour
            size = self.driver.get_window_size()

            gesture.update(
                {
                    "left": int(size["width"] * 0.1),
                    "top": int(size["height"] * 0.2),
                    "width": int(size["width"] * 0.8),
                    "height": int(size["height"] * 0.6)
                }
            )

        can_scroll_more = self.driver.execute_script(
            "mobile: scrollGesture",
            gesture
        )

        self.logger.info(
            f"Scroll gesture completed. "
            f"Appium reports can scroll further: {can_scroll_more}"
        )

        return can_scroll_more

    # Capture visible element positions for movement verification
    def get_visible_element_snapshot(self, locator):

        elements = self.driver.find_elements(*locator)

        snapshot = []

        for element in elements:

            try:

                if not element.is_displayed():
                    continue

                text = element.text
                rect = element.rect

                snapshot.append(
                    (
                        text,
                        rect["x"],
                        rect["y"],
                        rect["width"],
                        rect["height"]
                    )
                )

            except StaleElementReferenceException:

                # Do not use a partially captured snapshot
                self.logger.debug(
                    "Element became stale during snapshot capture"
                )

                return None

        if not snapshot:

            self.logger.debug(
                f"No visible elements found for snapshot: {locator}"
            )

            return None

        # Ensure consistent ordering across captures
        snapshot.sort(
            key=lambda item: (
                item[2],
                item[1],
                item[0]
            )
        )

        self.logger.debug(
            f"Captured {len(snapshot)} visible elements"
        )

        return tuple(snapshot)

    # Wait until visible element positions become stable
    def wait_for_stable_snapshot(
        self,
        locator,
        timeout=5,
        stable_samples=3
    ):

        if timeout <= 0:

            raise ValueError(
                "Snapshot timeout must be greater than zero."
            )

        if (
            not isinstance(stable_samples, int)
            or stable_samples < 2
        ):

            raise ValueError(
                "stable_samples must be an integer of at least 2."
            )

        previous_snapshot = None
        consecutive_samples = 0

        def snapshot_is_stable(driver):

            nonlocal previous_snapshot
            nonlocal consecutive_samples

            current_snapshot = (
                self.get_visible_element_snapshot(locator)
            )

            if current_snapshot is None:

                previous_snapshot = None
                consecutive_samples = 0

                return False

            if current_snapshot == previous_snapshot:

                consecutive_samples += 1

            else:

                previous_snapshot = current_snapshot
                consecutive_samples = 1

            if consecutive_samples >= stable_samples:

                return current_snapshot

            return False

        try:

            snapshot = WebDriverWait(
                self.driver,
                timeout,
                poll_frequency=0.5
            ).until(snapshot_is_stable)

            self.logger.debug(
                "Visible element positions are stable"
            )

            return snapshot

        except TimeoutException as error:

            message = (
                "Visible element positions did not stabilise "
                f"within {timeout} seconds. Locator: {locator}"
            )

            self.logger.error(message)

            raise TimeoutException(message) from error

    # Safely format text for XPath expressions
    @staticmethod
    def _xpath_literal(text):

        if "'" not in text:
            return f"'{text}'"

        if '"' not in text:
            return f'"{text}"'

        parts = text.split("'")

        arguments = []

        for index, part in enumerate(parts):

            if index > 0:
                arguments.append('"\'"')

            arguments.append(f"'{part}'")

        return "concat(" + ", ".join(arguments) + ")"

    # Find visible element without an explicit wait
    def _find_visible_element(self, locator):

        elements = self.driver.find_elements(*locator)

        for element in elements:

            try:

                if element.is_displayed():
                    return element

            except StaleElementReferenceException:
                continue

        return None

    # Scroll until matching text is visible
    def scroll_to_text(self, text, max_scrolls=5):

        if not isinstance(text, str) or not text.strip():

            raise ValueError(
                "Text must be a non-empty string."
            )

        if not isinstance(max_scrolls, int) or max_scrolls < 0:

            raise ValueError(
                "max_scrolls must be a non-negative integer."
            )

        self.logger.info(
            f"Scrolling to element with text: {text}"
        )

        xpath_text = self._xpath_literal(text)

        locator = (
            AppiumBy.XPATH,
            f"//*[@text={xpath_text}]"
        )

        for attempt in range(max_scrolls + 1):

            element = self._find_visible_element(locator)

            if element is not None:

                self.logger.info(
                    f"Element found: {text}"
                )

                return element

            if attempt == max_scrolls:
                break

            self.logger.info(
                f"Scroll attempt {attempt + 1}/{max_scrolls}"
            )

            can_scroll_more = self.scroll("down")

            if can_scroll_more is False:

                self.logger.info(
                    "Appium reports the end of the scrollable area"
                )

                element = self._find_visible_element(locator)

                if element is not None:

                    self.logger.info(
                        f"Element found: {text}"
                    )

                    return element

                break

        message = (
            f"Could not find element with text '{text}' "
            f"within {max_scrolls} scroll attempts."
        )

        self.logger.error(message)

        raise NoSuchElementException(message)
