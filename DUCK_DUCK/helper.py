import time
from selenium import webdriver
from DUCK_DUCK.TestData import data

class Helper:
    
    def my_browser(self):
        browser = webdriver.Chrome()
        browser.maximize_window()
        return browser
    
    
    def navigate_to_page(self, browser):
        browser.get(data.url)
        time.sleep(3)
        
    
    def close_browser(self, browser):
        if browser:
            browser.quit()