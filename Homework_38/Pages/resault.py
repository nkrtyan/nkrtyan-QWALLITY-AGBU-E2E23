from selenium.webdriver.common.by import By
from helper import Helper

class ResultPage(Helper):
    RESULTS_CONTAINER = (By.CSS_SELECTOR, "[data-testid='mainline']")
    RESULT_TITLES = (By.CSS_SELECTOR, "[data-testid='result-title-a']")
    NO_RESULTS_MESSAGE = (By.XPATH, "//*[contains(text(), 'No results found')]")
    RESULT_PAGE_SEARCH_INPUT = (By.ID, "search_form_input")

    def __init__(self, driver):
        super().__init__(driver)

    def is_results_displayed(self):
        try:
            self.find_element(self.RESULTS_CONTAINER)
            links = self.driver.find_elements(*self.RESULT_TITLES)
            self.logger.info(f"Total search results found: {len(links)}")
            return len(links) > 0
        except Exception as e:
            self.logger.warning(f"No search results found: {e}")
            return False

    def are_results_relevant_to_query(self, query):
        """
        Verifies that the returned results are properly filtered/sorted
        by checking if keywords from the search query appear in the top results.
        """
        self.find_element(self.RESULTS_CONTAINER)
        result_elements = self.driver.find_elements(*self.RESULT_TITLES)
        keywords = [word.lower() for word in query.split()]

        matched_count = 0
        for index, element in enumerate(result_elements[:5], start=1):
            title_text = element.text.lower()
            self.logger.info(f"Result #{index} title: '{element.text}'")
            if any(keyword in title_text for keyword in keywords):
                matched_count += 1

        self.logger.info(f"Relevant results among top 5: {matched_count}/5")
        return matched_count > 0

    def is_no_results_message_displayed(self):
        try:
            element = self.find_element(self.NO_RESULTS_MESSAGE)
            self.logger.info(f"Displayed empty-state message: '{element.text}'")
            return element.is_displayed()
        except Exception as e:
            self.logger.error(f"'No results found' message was not displayed: {e}")
            return False

    def get_persisted_search_input_text(self):
        return self.get_input_value(self.RESULT_PAGE_SEARCH_INPUT)
