import time
import logging
import pytest
from pom.search_page import DuckDuckGoSearchPage
from pom.result_page import DuckDuckGoResultPage
import test_data


@pytest.mark.parametrize(
    "case",
    test_data.test_cases,
    ids=[case["id"] for case in test_data.test_cases],
)
def test_duckduckgo_search(browser, case):
    logging.info(f"Starting test case: {case['id']}")

    search_page = DuckDuckGoSearchPage(browser)
    search_page.search(case["phrase"])
    time.sleep(2)

    result_page = DuckDuckGoResultPage(browser)

    if case["expect_results"]:
        assert result_page.link_div_count() > 0, f"[{case['id']}] No result"
        assert result_page.search_input_value() == case["phrase"], (
            f"[{case['id']}] Searched phrase is incorrect in result searched field"
        )
    else:
        assert result_page.link_div_count() == 0, (
            f"[{case['id']}] Expected no results, got {result_page.link_div_count()}"
        )

    logging.info(f"PASSED: {case['id']}")