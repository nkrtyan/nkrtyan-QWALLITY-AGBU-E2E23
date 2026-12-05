from selenium.webdriver.common.by import By

class DuckDuckResultPage:
    link_divs = (By.XPATH, '//a[@class="eVNpHGjtxRBq_gLOfGDr LQNqh2U1kzYxREs65IJu"]')
    search_input = (By.ID, "search_form_input")
    
    def __init__(self, browser):
        self.browser = browser
        
    def link_div_count(self):
        links = self.browser.find_elements(*self.link_divs)
        print(f"{len(links)} elements are displayed.")
        return len(links)
    
    def search_input_value(self):
        searches = self.browser.find_element(*self.search_input)
        return searches.get_attribute("value")
    