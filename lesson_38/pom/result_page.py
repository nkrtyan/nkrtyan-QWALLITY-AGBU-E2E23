from selenium.webdriver.common.by import By
from pom.base_page import BasePage


class DuckDuckGoResultPage(BasePage):
    link_divs = (By.XPATH, '//a[@class="eVNpHGjtxRBq_gLOfGDr LQNqh2U1kzYxREs65IJu"]')
    search_input = (By.ID, "search_form_input")

    def __init__(self, browser, timeout=10):
        super().__init__(browser, timeout)

    def link_div_count(self):
        links = self.find_all(self.link_divs)
        count = len(links)
        self.logger.info(f"Found {count} result links")
        return count

    def search_input_value(self):
        value = self.find(self.search_input).get_attribute("value")
        self.logger.info(f"Result search bar value: '{value}'")
        return value