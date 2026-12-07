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
    search_page.search(data.input_text1)
    time.sleep(2)

    
    result_page = DuckDuckGoResultPage(browser)
    
    assert result_page.link_div_count() > 0, "No result"
    print(result_page.link_div_count())
    assert result_page.search_input_value() == data.input_text1, "Searched phrase is incorrect in result searched field"
    
   
    helper_obj.close_browser(browser)
    print("Successfuly past")


#Activate Chrome browser, Search for the phrase, Verify that results appear, Close browser