from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from lib.helpers import Helper


class DuckDuckGoSearchPage(Helper):

    search_input = (By.ID, "searchbox_input")

    def search_phrase(self, phrase):
        try:
            self.find_and_send_keys(self.search_input, phrase + Keys.ENTER)
            self.test_logger.info(f"Searched for phrase: {phrase}")
        except Exception as e:
            self._error_with_screenshot(f"Search failed for phrase '{phrase}': {e}")
            raise