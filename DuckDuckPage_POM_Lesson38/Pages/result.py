from selenium.webdriver.common.by import By

class DuckDuckGoResultPage:

    link_divs = (By.CSS_SELECTOR, ".EKtkFWMYpwzMKOYr0GYm LQVY1Jpkk8nyJ6HBWKAk")
    search_input = (By.ID, 'search_form_input')
    no_results_message = (By.XPATH, "//*[contains(text(), 'No results found')]")

    def __init__(self, browser):
        self.browser = browser

    def link_div_count(self):
        link_divs = self.browser.find_elements(*self.link_divs)
        print(f"{len(link_divs)} elements are displayed.")
        return len(link_divs)

    def search_input_value(self):
        search_input = self.browser.find_element(*self.search_input)
        return search_input.get_attribute('value')

    def no_results_value(self):
        messages = self.browser.find_elements(*self.no_results_message)
        if messages:
            return messages[0].text
        return None

    