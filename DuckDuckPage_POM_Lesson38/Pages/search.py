from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from helper import Helper


class DuckDuckGoSearchPage(Helper):

    search_input = (By.NAME, 'q')

    def __init__(self, browser, logging_setup):
        self.browser = browser
        self.logging_setup = logging_setup

    def search(self, phrase):
        try:
            self.find_and_send_keys(self.search_input, phrase + Keys.ENTER)
        except Exception as e:
            self._error_with_screenshot(f"Search failed for phrase '{phrase}': {e}")
            raise