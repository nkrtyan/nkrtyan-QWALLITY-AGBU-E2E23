import logging
import pytest

from Pages.search import DuckDuckGoSearchPage
from Pages.result import DuckDuckGoResultPage
from TestData import data


@pytest.mark.negative
def test_negative_case(browser, logging_setup):

    logging.info("Starting negative test")

    search_page = DuckDuckGoSearchPage(browser, logging_setup)
    search_page.navigate_to_page(data.url)

    logging.info(f"Searching for '{data.negative_phrase}'")
    search_page.search(data.negative_phrase)

    result_page = DuckDuckGoResultPage(browser, logging_setup)
    result_page.wait_for_no_results()

    count = result_page.link_div_count()
    logging.info(f"Results found: {count}")
    assert count == 0, "Unexpected search results found"
    message = result_page.no_results_value()
    logging.info(f"No results message: {message}")
    assert message != "", "No results message is missing"
    logging.info("Negative test passed,'No results found' displayed as expected.")
