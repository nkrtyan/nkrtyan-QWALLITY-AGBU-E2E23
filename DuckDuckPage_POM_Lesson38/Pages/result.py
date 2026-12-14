
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DuckDuckGoResultPage:

    link_divs = (By.CSS_SELECTOR, ".EKtkFWMYpwzMKOYr0GYm LQVY1Jpkk8nyJ6HBWKAk")
    search_input = (By.ID, 'search_form_input')
    no_results_message = (By.XPATH, "//*[contains(text(), 'No results found')]")

    def __init__(self, browser):
        self.browser = browser

    def wait_for_results(self):

        WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located(self.link_divs)
        )

    def wait_for_no_results(self):

        WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(self.no_results_message)
        )

    def link_div_count(self):

        link_divs = self.browser.find_elements(*self.link_divs)

        logging.info(f"{len(link_divs)} elements are displayed.")

        return len(link_divs)

    def search_input_value(self):

        search_input = self.browser.find_element(*self.search_input)

        return search_input.get_attribute('value')

    def no_results_value(self):

        messages = self.browser.find_elements(*self.no_results_message)

        if len(messages) > 0:
            return messages[0].text
        else:
            return ""

    