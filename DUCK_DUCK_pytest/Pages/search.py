from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from lib.helper import Helper
import config

class DuckDuckSearchPage(Helper):
    search_input = (By.NAME, "q")
        
    def search_page(self):
        try:
            self.go_to_page(config.url)
            self.test_logger.info('Opened DuckDuckGo search page')
        except Exception as e:
            self.test_logger.error(f'Open search page failed: {e}')
            raise

    
    def is_search_input_displayed(self):
        try:
            return self.is_displayed(self.search_input)
        except Exception as e:
            self.test_logger.error(f'Search input check failed: {e}')
            raise
        
        
    def submit_search(self, phrase):
        try:
            self.find_and_send_keys(self.search_input, phrase + Keys.ENTER)
            self.test_logger.info(f'Submitted search ({len(phrase)} chars)')
        except Exception as e:
            self.test_logger.error(f'Submit search failed: {e}')
            raise