import time
import os
import logging
from selenium import webdriver
from DUCK_DUCK.TestData import data

class Helper:
    def __init__(self):
        self.setup_logging()
    
    def setup_logging(self):
        log_path = os.path.join("DUCK_DUCK_pytest", "app.log")
        logging.basicConfig(
            level=logging.INFO,
            filename=log_path,
            format="%(asctime)s - %(levelname)s: %(message)s",
            filemode="w",
            datefmt="%Y-%m-%d %H:%M:%S",
            force=True
        )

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