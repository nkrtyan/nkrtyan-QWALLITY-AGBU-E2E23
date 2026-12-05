from DUCK_DUCK.Pages.search import DuckDuckSearchPage
from DUCK_DUCK.Pages.result import DuckDuckResultPage
from DUCK_DUCK.helper import Helper
from DUCK_DUCK.TestData import data
import logging
import time


if __name__ == "__main__":
    helper_obj = Helper()
    browser = helper_obj.my_browser()
    helper_obj.setup_logging()
    try:
        search_page = DuckDuckSearchPage(browser)
        helper_obj.navigate_to_page(browser)
        logging.info(f"Searching for '{data.phrase}'")
        search_page.search(data.phrase)
        time.sleep(2)
        
        result_page = DuckDuckResultPage(browser)
        count = result_page.link_div_count()
        logging.info(f"Results found: {count}")
        assert count > 0, "No result"
        
        value = result_page.search_input_value()
        logging.info(f"Search input value: '{value}'")
        assert value == data.phrase, "Search input value does not match the search phrase"

        
        logging.info("Test completed successfully.")
    except Exception as e:
        logging.error(f"Test failed: {e}")
        raise
    finally:
        helper_obj.close_browser(browser)
       