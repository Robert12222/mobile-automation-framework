from config.settings import Settings
from utils.logger import get_logger
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from appium.webdriver.common.appiumby import AppiumBy


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Settings.EXPLICIT_WAIT)
        self.logger = get_logger(self.__class__.__name__)

    def find_element(self, locator):
        self.logger.info(f"Finding element: {locator}")

        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator):
        self.logger.info(f"Clicking element: {locator}")

        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        element.click()

    def get_text(self, locator):
        self.logger.info(f"Getting text from: {locator}")

        return self.find_element(locator).text

    def is_displayed(self, locator):
        self.logger.info(f"Checking element visibility: {locator}")

        return self.find_element(locator).is_displayed()

    def enter_text(self, locator, text):
        self.logger.info(f"Entering text into: {locator}")

        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def scroll(self, direction="down", percent=0.75):
        self.logger.info(f"Scrolling {direction}")

        size = self.driver.get_window_size()

        return self.driver.execute_script(
            "mobile: scrollGesture",
            {
                "left": int(size["width"] * 0.1),
                "top": int(size["height"] * 0.2),
                "width": int(size["width"] * 0.8),
                "height": int(size["height"] * 0.6),
                "direction": direction,
                "percent": percent
            }
        )

    def scroll_to_text(self, text, max_scrolls=5):
        self.logger.info(f"Scrolling to element with text: {text}")

        locator = (
            AppiumBy.XPATH,
            f'//*[@text="{text}"]'
        )

        for attempt in range(max_scrolls + 1):

            elements = self.driver.find_elements(*locator)

            for element in elements:
                if element.is_displayed():
                    self.logger.info(f"Element found: {text}")
                    return element

            if attempt == max_scrolls:
                break

            can_scroll_more = self.scroll("down")

            if not can_scroll_more:
                elements = self.driver.find_elements(*locator)

                for element in elements:
                    if element.is_displayed():
                        return element

                break

        raise NoSuchElementException(
            f"Could not find element with text: {text}"
        )