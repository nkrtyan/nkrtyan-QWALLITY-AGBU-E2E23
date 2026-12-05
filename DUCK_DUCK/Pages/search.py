from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class DuckDuckSearchPage:
    search_input = (By.NAME, "q")
    
    def __init__(self, browser):
        self.browser = browser
        
    
    def search(self, phrase):
        search_inputs = self.browser.find_element(*self.search_input)
        search_inputs.send_keys(phrase + Keys.ENTER)

    