from selenium import webdriver
from Pages.home_serche import HomeSearchPage
from Pages.resault import ResultPage
from Test_Data.data import TestData
from selenium.webdriver.chrome.service import Service
import sys
import os
import logging
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

driver_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'chromedriver.exe'))
service = Service(executable_path=driver_path)
driver = webdriver.Chrome(service=service)
logger = logging.getLogger("NegativeSearchTest")

def test_negative_search_nonsense_input():
    logger.info("=== STARTING NEGATIVE SEARCH TEST (NONSENSE QUERY) ===")
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        home_page = HomeSearchPage(driver)
        result_page = ResultPage(driver)

        home_page.open_url(TestData.URL)

        home_page.enter_search_query(TestData.NONSENSE_QUERY)

        actual_input = home_page.get_search_input_text()
        assert actual_input == TestData.NONSENSE_QUERY, (
            f"Search input processed text incorrectly! Expected: '{TestData.NONSENSE_QUERY}', Actual: '{actual_input}'"
        )

        home_page.submit_search()

        assert not result_page.is_results_displayed(), "Unexpected results were returned for a nonsense query."
        assert result_page.is_no_results_message_displayed(), (
            "Expected 'No results found' message to be displayed."
        )

        persisted_text = result_page.get_persisted_search_input_text()
        assert persisted_text == TestData.NONSENSE_QUERY, (
            f"Search input on results page lost the query! Expected: '{TestData.NONSENSE_QUERY}', Actual: '{persisted_text}'"
        )

        logger.info("PASSED: Negative search test completed successfully!")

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
    test_negative_search_nonsense_input()
