from Lesson_38_Duck.Pages.search import DuckDuckGoSearchPage
from Lesson_38_Duck.Pages.result import DuckDuckGoResultPage
from Lesson_38_Duck.helper import Helper
from Lesson_38_Duck.Test_Data import data
import time


if __name__ == "__main__":

    
    helper_obj = Helper()
    browser = helper_obj.my_browser()

    
    search_page = DuckDuckGoSearchPage(browser)
    helper_obj.navigate_to_page(browser)
    search_page.search(data.input_text)
    time.sleep(2)

    
    result_page = DuckDuckGoResultPage(browser)
    assert result_page.no_result_found() > 0, "No results message not found"
    print(result_page.no_result_found())
    
    
   
    helper_obj.close_browser(browser)
    print("No result found")


#Activate Chrome browser, Search for the phrase, Verify that results appear, Close browser