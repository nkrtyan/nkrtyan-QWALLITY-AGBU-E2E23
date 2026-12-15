import pytest

from Pages.search import DuckDuckSearchPage
from Pages.result import DuckDuckResultPage
from TestData import data


@pytest.mark.positive
def test_search_returns_results(browser, test_logger):
    search_page = DuckDuckSearchPage(browser, test_logger)
    search_page.search_page()
    assert search_page.is_search_input_displayed(), "Search input is not displayed"

    test_logger.info(f"Searching for '{data.phrase}'")
    search_page.submit_search(data.phrase)

    result_page = DuckDuckResultPage(browser, test_logger)
    result_page.wait_for_results_page()
    count = result_page.link_div_count()
    test_logger.info(f"Results found: {count}")
    assert count > 0, "No result"

    value = result_page.search_input_value()
    test_logger.info(f"Search input value: '{value}'")
    assert value == data.phrase, "Search input value does not match the search phrase"
