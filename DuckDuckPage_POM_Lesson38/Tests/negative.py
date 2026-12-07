from Pages.search import DuckDuckGoSearchPage
from Pages.result import DuckDuckGoResultPage
from Lib import Helper
from TestData import data
import time

if __name__ == "__main__":

    helper_obj = Helper()
    browser = helper_obj.my_browser()

    search_page = DuckDuckGoSearchPage(browser)
    search_page.search(data.negative_phrase)
    time.sleep(2)

    result_page = DuckDuckGoResultPage(browser)
    assert result_page.link_div_count() == 0, "Unexpected search results found"
    assert result_page.no_results_value() is not None, "No results message is missing"

    print("Negative test passed successfully!")

    helper_obj.close_browser()
