import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from helper import Helper


class DuckDuckGoResultPage(Helper):

    link_divs = (By.CSS_SELECTOR, "article[data-testid='result']")
    search_input = (By.NAME, 'q')
    no_results_message = (By.XPATH, "//*[contains(text(), 'No results found')]")

    def __init__(self, browser, logging_setup):
        self.browser = browser
        self.logging_setup = logging_setup

    def wait_for_results(self, timeout=10):
        try:
            WebDriverWait(self.browser, timeout).until(
                EC.presence_of_all_elements_located(self.link_divs))
        except Exception as e:
            self._error_with_screenshot(f"Results did not appear: {e}")
            raise

    def wait_for_no_results(self, timeout=10):
        try:
            WebDriverWait(self.browser, timeout).until(
                EC.visibility_of_element_located(self.no_results_message))
        except Exception as e:
            self._error_with_screenshot(f"'No results' message did not appear: {e}")
            raise

    def link_div_count(self):
        try:
            link_divs = self.browser.find_elements(*self.link_divs)
            self.logging_setup.info(f"{len(link_divs)} elements are displayed")
            return len(link_divs)
        except Exception as e:
            self._error_with_screenshot(f"Failed to count result links: {e}")
            raise

    def search_input_value(self):
        try:
            return self.browser.find_element(*self.search_input).get_attribute("value")
        except Exception as e:
            self._error_with_screenshot(f"Failed to get search input value: {e}")
            raise

    def no_results_value(self):
        try:
            return self.browser.find_element(*self.no_results_message).text
        except Exception as e:
            self._error_with_screenshot(f"Failed to get no-result text: {e}")
            raise

    

    