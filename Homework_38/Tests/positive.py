import sys
import os
import logging

# Add parent directory (lesson_38) to sys.path so Python can locate Pages, Test_Data, and helper
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from selenium import webdriver
from Pages.home_serche import HomeSearchPage
from Pages.resault import ResultPage
from Test_Data.data import TestData
from selenium.webdriver.chrome.service import Service

driver_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'chromedriver.exe'))
service = Service(executable_path=driver_path)
driver = webdriver.Chrome(service=service)
logger = logging.getLogger("PositiveSearchTest")

def test_positive_search():
    logger.info("=== STARTING POSITIVE SEARCH TEST ===")
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        home_page = HomeSearchPage(driver)
        result_page = ResultPage(driver)

        home_page.open_url(TestData.URL)

        home_page.enter_search_query(TestData.VALID_SEARCH_QUERY)

        entered_text = home_page.get_search_input_text()
        assert entered_text == TestData.VALID_SEARCH_QUERY, (
            f"Input mismatch! Expected: '{TestData.VALID_SEARCH_QUERY}', Actual: '{entered_text}'"
        )

        home_page.submit_search()

        assert result_page.is_results_displayed(), "Search results were not displayed."
        assert result_page.are_results_relevant_to_query(TestData.VALID_SEARCH_QUERY), (
            f"Search results do not match the queried text: '{TestData.VALID_SEARCH_QUERY}'"
        )
        assert TestData.VALID_SEARCH_QUERY in result_page.get_title(), "Page title does not contain search query."

        logger.info("PASSED: Positive search test completed successfully!")

    except AssertionError as ae:
        logger.error(f"FAILED (AssertionError): {ae}")
        raise
    except Exception as ex:
        logger.critical(f"ERROR (Unexpected exception): {ex}")
        raise
    finally:
        logger.info("Closing browser.\n")
        driver.quit()

if __name__ == "__main__":
    test_positive_search()