from config.settings import Settings
from utils.logger import get_logger
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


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