import pytest

from Pages.search import DuckDuckSearchPage
from Pages.result import DuckDuckResultPage
from TestData import data


@pytest.mark.negative
def test_invalid_search_shows_no_results(browser, test_logger):
    search_page = DuckDuckSearchPage(browser, test_logger)
    search_page.search_page()
    assert search_page.is_search_input_displayed(), "Search input is not displayed"

    test_logger.info(f"Searching for invalid phrase '{data.negative_phrase}'")
    search_page.submit_search(data.negative_phrase)

    result_page = DuckDuckResultPage(browser, test_logger)
    result_page.wait_for_results_page()
    count = result_page.link_div_count()
    test_logger.info(f"Results found: {count}")
    assert count == 0, "Results were found, but none were expected"

    message = result_page.no_results_value()
    test_logger.info(f"Message on page: {message}")
    assert message is not None, "'No results found' message is not displayed"
    assert "No results found" in message, "Unexpected message text"