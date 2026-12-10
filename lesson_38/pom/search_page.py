import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


class DuckDuckGoSearchPage:
    search_input = (By.ID, "searchbox_input")

    def __init__(self, browser):
        self.browser = browser

    def search(self, phrase):
        logging.info(f"Entering search phrase: '{phrase}'")
        search_input = self.browser.find_element(*self.search_input)
        search_input.send_keys(phrase + Keys.ENTER)