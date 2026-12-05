from DUCK_DUCK.Pages.search import DuckDuckSearchPage
from DUCK_DUCK.Pages.result import DuckDuckResultPage
from DUCK_DUCK.helper import Helper
from DUCK_DUCK.TestData import data
import logging
import time


if __name__ == "__main__":
    helper_obj = Helper()
    browser = helper_obj.my_browser()

    try:
        search_page = DuckDuckSearchPage(browser)
        helper_obj.navigate_to_page(browser)

        logging.info(f"Searching for invalid phrase '{data.negative_phrase}'")
        search_page.search(data.negative_phrase)
        time.sleep(2)

        result_page = DuckDuckResultPage(browser)

        count = result_page.link_div_count()
        logging.info(f"Results found: {count}")
        assert count == 0, "Results were found, but none were expected"

        message = result_page.no_results_value()
        logging.info(f"Message on page: {message}")
        assert message is not None, "'No results found' message is not displayed"
        assert "No results found" in message, "Unexpected message text"

        logging.info("Negative test completed successfully.")
    except Exception as e:
        logging.error(f"Test failed: {e}")
        raise
    finally:
        helper_obj.close_browser(browser)