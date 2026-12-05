from DUCK_DUCK.Pages.search import DuckDuckSearchPage
from DUCK_DUCK.Pages.result import DuckDuckResultPage
from DUCK_DUCK.helper import Helper
from DUCK_DUCK.TestData import data
import time


if __name__ == "__main__":
    helper_obj = Helper()
    browser = helper_obj.my_browser()
    try:
        helper_obj.navigate_to_page(browser)
        search_page = DuckDuckSearchPage(browser)
        helper_obj.navigate_to_page(browser)
        search_page.search(data.phrase)
        time.sleep(2)
        
        result_page = DuckDuckResultPage(browser)
        assert result_page.link_div_count() > 0, "No result"
        assert result_page.search_input_value() == data.phrase, "Search input value does not match the search phrase"
        print(f"Search phrase '{data.phrase}' is present in the search input field.")
        print("Test completed successfully.")
    except AssertionError as e:
        print(f"Assertion Error: {e}")
    finally:
        helper_obj.close_browser(browser)
       