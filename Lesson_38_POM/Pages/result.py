from selenium.webdriver.common.by import By
import os

class DuckDuck_result:

    link_divs=(By.XPATH, '//a[@class="eVNpHGjtxRBq_gLOfGDr LQNqh2U1kzYxREs65IJu"]')
    search_loc=(By.ID,"search_form_input")
    no_result_loc=(By.XPATH, '//*[contains(text(), "No results found")]')
    

    def __init__(self, browser):
        self.browser=browser

    def link_div_count (self):
        link_divs=self.browser.find_elements(*self.link_divs)
        print(f"{len(link_divs)} elements are displayed")  
        return len (link_divs)

    def search_input_value(self):
        search_input=self.browser.find_element(*self.search_loc)
        return search_input.get_attribute("value") 

    def save_screenshot(self, filename="result_page.png"):
        os.makedirs("Screenshots", exist_ok=True)
        filepath = os.path.join("Screenshots", filename)
        self.browser.save_screenshot(filepath)
    
    def no_result_text(self):
        return self.browser.find_element(*self.no_result_loc).text 
   