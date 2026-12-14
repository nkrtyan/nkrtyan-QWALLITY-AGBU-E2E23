from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class DuckDuckGoSearchPage:
    search_input =(By.CSS_SELECTOR,"textarea[name='q'][data-mode='search']")

    def __init__(self, browser):
        self.browser = browser

    def search(self, input_text):
        search_input = self.browser.find_element(*self.search_input)
        search_input.send_keys(input_text + Keys.ENTER)
        
    def search(self, input_text1):
        search_input = self.browser.find_element(*self.search_input)
        search_input.send_keys(input_text1 + Keys.ENTER)