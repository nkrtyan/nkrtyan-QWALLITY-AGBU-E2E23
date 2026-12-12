import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, browser, timeout: int = 10):
        self.browser = browser
        self.wait = WebDriverWait(browser, timeout)
        self.logger = logging.getLogger(self.__class__.__name__)

    def find(self, locator):
        return self.browser.find_element(*locator)

    def find_all(self, locator):
        return self.browser.find_elements(*locator)

    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))