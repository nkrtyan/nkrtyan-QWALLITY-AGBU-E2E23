import logging
from DUCK_DUCK.helper import Helper
from selenium.webdriver.common.by import By

class DuckDuckResultPage:
    link_divs = (By.XPATH, '//a[@class="eVNpHGjtxRBq_gLOfGDr LQNqh2U1kzYxREs65IJu"]')
    search_input = (By.ID, "search_form_input")
    no_results_message = (By.XPATH, '//span[contains(text(), "No results found for")]')
    
    def __init__(self, browser):
        self.browser = browser
        
    def link_div_count(self):
        links = self.browser.find_elements(*self.link_divs)
        logging.info(f"{len(links)} elements are displayed.")
        return len(links)
    
    def search_input_value(self):
        searches = self.browser.find_element(*self.search_input)
        return searches.get_attribute("value")
    
    def no_results_value(self):
        messages = self.browser.find_elements(*self.no_results_message)
        if messages:
            return messages[0].text
        return None