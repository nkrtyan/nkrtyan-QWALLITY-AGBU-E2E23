from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pom.base_page import BasePage


class DuckDuckGoSearchPage(BasePage):
    search_input = (By.ID, "searchbox_input")

    def __init__(self, browser, timeout: int = 10):
        super().__init__(browser, timeout)

    def search(self, phrase: str):
        self.logger.info(f"Entering search phrase: '{phrase}'")
        elem = self.wait_visible(self.search_input)
        elem.clear()
        elem.send_keys(phrase + Keys.ENTER)