from Pages.search import DuckDuck_Search_page
from Pages.result import DuckDuck_result
from Test_data import data
import pytest



@pytest.mark.smoke
def test_negative_case(get_driver, test_logger):
    test_logger.info("Starting negative search test")

    search_page = DuckDuck_Search_page(get_driver, test_logger)
    search_page.navigate_to_page(data.url)

    test_logger.info(f"Searching for negative phrase - {data.neg_phrase}")
    search_page.search(data.neg_phrase)

    result_page = DuckDuck_result(get_driver, test_logger)
    assert result_page.link_div_count() == 0, "Expected 0 results, but links were found"
    assert (
        "No results found" in result_page.no_result_text()
    ), "No-result message was not displayed"
    

    test_logger.info("Negative test passed: 'No results found' displayed as expected.")