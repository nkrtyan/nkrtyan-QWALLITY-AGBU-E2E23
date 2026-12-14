
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DuckDuckGoSearchPage:

    search_input = (By.NAME, 'q')

    def __init__(self, browser):
        self.browser = browser

    def search(self, phrase):

        search_input = self.browser.find_element(*self.search_input)

        search_input.send_keys(phrase + Keys.ENTER)

        WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located(
                (By.ID, 'search_form_input')
            )
        )

