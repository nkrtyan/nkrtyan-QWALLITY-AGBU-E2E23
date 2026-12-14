from Pages.search import DuckDuck_Search_page
from Pages.result import DuckDuck_result
from Test_data import data
import pytest



@pytest.mark.smoke
def test_positive_case(get_driver, test_logger):
    test_logger.info("Starting positive search test")

    search_page = DuckDuck_Search_page(get_driver, test_logger)
    search_page.navigate_to_page(data.url)

    test_logger.info(f"Searching for phrase: {data.phrase}")
    search_page.search(data.phrase)

    test_logger.info("Verifying positive results")
    result_page = DuckDuck_result(get_driver, test_logger)
    assert result_page.link_div_count() > 0, "No Result"
    assert (
        result_page.search_input_value() == data.phrase
    ), "Search result is incorrect in result search"
    test_logger.info(f"Search field contains the same {data.phrase}.")
    

    test_logger.info("The test is passed")