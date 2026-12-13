import config
from pages.search_page import DuckDuckGoSearchPage
from pages.result_page import DuckDuckGoResultPage
from testdata.test_data import negative_phrase


def test_duckduckgo_negative_search(get_driver, test_logger):
    search_page = DuckDuckGoSearchPage(get_driver, test_logger)
    result_page = DuckDuckGoResultPage(get_driver, test_logger)

    search_page.go_to_page(config.duckduckgo_url)
    search_page.search_phrase(negative_phrase)

    results_count = result_page.get_results_count()
    result_page.log_result_summary(negative_phrase, results_count, config.output_file)

    assert results_count == 0, f"Expected 0 results for '{negative_phrase}', but got {results_count}"