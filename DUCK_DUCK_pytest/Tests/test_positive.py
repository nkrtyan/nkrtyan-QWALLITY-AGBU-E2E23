import logging
import time

import pytest

from DUCK_DUCK.Pages.search import DuckDuckSearchPage
from DUCK_DUCK.Pages.result import DuckDuckResultPage
from DUCK_DUCK.TestData import data


@pytest.mark.positive
def test_search_returns_results(browser, helper):
    search_page = DuckDuckSearchPage(browser)
    helper.navigate_to_page(browser)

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
