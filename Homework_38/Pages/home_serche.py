from selenium.webdriver.common.by import By
from helper import Helper

class HomeSearchPage(Helper):
    SEARCH_INPUT = (By.ID, "searchbox_input")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        super().__init__(driver)

    def enter_search_query(self, text):
        self.logger.info(f"Entering query '{text}' into search input")
        self.write_text(self.SEARCH_INPUT, text)

    def get_search_input_text(self):
        return self.get_input_value(self.SEARCH_INPUT)

    def submit_search(self):
        self.logger.info("Clicking the search submit button")
        self.click(self.SEARCH_BUTTON)

    def search_for(self, text):
        self.enter_search_query(text)
        self.submit_search()
