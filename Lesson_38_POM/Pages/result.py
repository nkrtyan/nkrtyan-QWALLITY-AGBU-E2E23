from selenium.webdriver.common.by import By
from helper import Helper


class DuckDuck_result(Helper):

    link_divs = (By.XPATH, '//a[@class="eVNpHGjtxRBq_gLOfGDr LQNqh2U1kzYxREs65IJu"]')
    search_loc = (By.ID, "search_form_input")
    no_result_loc = (By.XPATH, '//*[contains(text(), "No results found")]')

    def __init__(self, driver, test_logger):
        self.driver = driver
        self.test_logger = test_logger

    def link_div_count(self):
        try:
            link_divs = self.driver.find_elements(*self.link_divs)
            self.test_logger.info(f"{len(link_divs)} elements are displayed")
            return len(link_divs)
        except Exception as e:
            self._error_with_screenshot(f"Failed to count result links: {e}")
            raise

    def search_input_value(self):
        try:
            search_input = self.driver.find_element(*self.search_loc)
            return search_input.get_attribute("value")
        except Exception as e:
            self._error_with_screenshot(f"Failed to get search input value: {e}")
            raise

    def no_result_text(self):
        try:
            return self.driver.find_element(*self.no_result_loc).text
        except Exception as e:
            self._error_with_screenshot(f"Failed to get no-result text: {e}")
            raise