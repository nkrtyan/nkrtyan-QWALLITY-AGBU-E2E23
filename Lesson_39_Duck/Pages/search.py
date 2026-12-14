from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DuckDuckGoSearchPage:
    search_input = (By.CSS_SELECTOR, "textarea[name='q'][data-mode='search']")

    def __init__(self, browser):
        self.browser = browser

    def search(self, input_text):
        search_field = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable(self.search_input)
        )
        search_field.send_keys(input_text + Keys.ENTER)
