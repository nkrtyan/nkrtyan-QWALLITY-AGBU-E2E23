import logging
import pytest

from Pages.search import DuckDuckGoSearchPage
from Pages.result import DuckDuckGoResultPage
from TestData import data


@pytest.mark.positive
def test_search_returns_results(browser, logging_setup):

    logging.info("Starting positive test")

    search_page = DuckDuckGoSearchPage(browser, logging_setup)
    search_page.navigate_to_page(data.url)

    logging.info(f"Searching for '{data.phrase}'")
    search_page.search(data.phrase)

    logging.info("Verifying positive results")
    result_page = DuckDuckGoResultPage(browser, logging_setup)
    result_page.wait_for_results()

    count = result_page.link_div_count()
    logging.info(f"Results found: {count}")
    assert count > 0, "No result"
    value = result_page.search_input_value()
    logging.info(f"Search input value: {value}")
    assert value == data.phrase, "Search result is incorrect in result search"

    logging.info(f"Search field contains the same {data.phrase}.")
    logging.info("Positive test passed")




