import logging
from selenium.webdriver.common.by import By


class DuckDuckGoResultPage:
    link_divs = (By.XPATH, '//a[@class="eVNpHGjtxRBq_gLOfGDr LQNqh2U1kzYxREs65IJu"]')
    search_input = (By.ID, "search_form_input")

    def __init__(self, browser):
        self.browser = browser

    def link_div_count(self):
        link_divs = self.browser.find_elements(*self.link_divs)
        count = len(link_divs)
        logging.info(f"Found {count} result links")
        return count

    def search_input_value(self):
        search_input = self.browser.find_element(*self.search_input)
        value = search_input.get_attribute("value")
        logging.info(f"Result search bar value: '{value}'")
        return value