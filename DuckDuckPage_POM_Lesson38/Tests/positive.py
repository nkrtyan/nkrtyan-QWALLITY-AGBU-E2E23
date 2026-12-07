from Pages.search import DuckDuckGoSearchPage
from Pages.result import DuckDuckGoResultPage
from Lib import Helper
from TestData import data
import time


if __name__ == "__main__":

    helper_obj = Helper()
    browser = helper_obj.my_browser()


    search_page = DuckDuckGoSearchPage(browser)
    helper_obj.navigate_to_page(browser)
    search_page.search(data.phrase)
    time.sleep(1)


    result_page = DuckDuckGoResultPage(browser)
    assert result_page.link_div_count() > 0, "No result"
    assert result_page.search_input_value() == data.phrase, "Searched phrase is incorrect in result search"
    print(f"Searched field contains the same {data.phrase}.")

    helper_obj.close_browser(browser)
    print("Test is passed!")




