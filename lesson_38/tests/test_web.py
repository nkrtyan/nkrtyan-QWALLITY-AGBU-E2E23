from pom.search_page import DuckDuckGoSearchPage
from pom.result_page import DuckDuckGoResultPage
from helper import Helper, setup_logger
import test_data
import time
import logging

setup_logger()

def run_test_case(case):
    logging.info(f"Starting test case: {case['name']}")
    helper_obj = Helper()
    browser = helper_obj.browser()

    try:
        search_page = DuckDuckGoSearchPage(browser)
        helper_obj.navigate_to_page(browser)
        search_page.search(case["phrase"])
        time.sleep(2)

        result_page = DuckDuckGoResultPage(browser)

        if case["expect_results"]:
            assert result_page.link_div_count() > 0, f"[{case['name']}] No result"
            assert result_page.search_input_value() == case["phrase"], (
                f"[{case['name']}] Searched phrase is incorrect in result searched field"
            )
        else:
            assert result_page.link_div_count() == 0, (
                f"[{case['name']}] Expected no results, got {result_page.link_div_count()}"
            )

        logging.info(f"PASSED: {case['name']}")
    except AssertionError as err:
        logging.error(f"FAILED: {case['name']} -> {err}")
        raise
    except Exception as err:
        logging.exception(f"ERROR: {case['name']} -> {err}")
        raise
    finally:
        helper_obj.close_browser(browser)


if __name__ == "__main__":
    setup_logger()
    for case in test_data.test_cases:
        run_test_case(case)