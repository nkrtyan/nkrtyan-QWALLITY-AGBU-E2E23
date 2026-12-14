import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from helper import Helper


class DuckDuck_Search_page(Helper):

    search_loc = (By.NAME, "q")

    def __init__(self, driver, test_logger=None):
        self.driver = driver
        self.test_logger = test_logger if test_logger is not None else logging.getLogger("DuckDuckGo")

    def search(self, phrase):
        try:
            self.find_and_send_keys(self.search_loc, phrase)
            elem = self.driver.find_element(*self.search_loc)
            elem.send_keys(Keys.ENTER)
        except Exception as e:
            self._error_with_screenshot(f"Search failed for phrase '{phrase}': {e}")
            raise