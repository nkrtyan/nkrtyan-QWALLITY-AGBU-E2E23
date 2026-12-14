
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DuckDuckGoResultPage:
    no_result = (By.XPATH, "//span[contains(text(), 'No results found')]")
    link_divs = (By.XPATH, '//a[@class="eVNpHGjtxRBq_gLOfGDr LQNqh2U1kzYxREs65IJu"]')
    search_input = (By.ID, 'search_form_input')

    def __init__(self, browser):
        self.browser = browser

    def link_div_count(self):
        link_divs = self.browser.find_elements(*self.link_divs)
        return len(link_divs)

    def search_input_value(self):
        search_input = WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located(self.search_input)
        )
        return search_input.get_attribute('value')

    def no_result_found(self):
        try:
            WebDriverWait(self.browser, 10).until(
                EC.visibility_of_element_located(self.no_result)
            )
            return True
        except:
            return False
