from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class DuckDuck_Search_page:

    search_loc=(By.NAME, 'q')

    def __init__(self, browser):
        self.browser=browser

    def search(self, phrase):
        search_input=self.browser.find_element(*self.search_loc)    
        search_input.send_keys(phrase + Keys.ENTER)