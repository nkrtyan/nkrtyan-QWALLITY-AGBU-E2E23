from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from lib.helpers import Helper


class DuckDuckGoResultPage(Helper):
    
    result_links = (By.CSS_SELECTOR, '[data-testid="result-title-a"]')

    def get_results_count(self, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            links = self.driver.find_elements(*self.result_links)
            count = len(links)
            self.test_logger.info(f"Result links count is - {count}")
            return count
        except Exception as e:
            self._error_with_screenshot(f"Failed to get results count: {e}")
            raise

    def log_result_summary(self, phrase, count, file_path):
        self.append_text_to_file(file_path, f"Query: '{phrase}' | Results count: {count}")