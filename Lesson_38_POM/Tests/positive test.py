from Pages.search import DuckDuck_Search_page
from Pages.result import DuckDuck_result
from helper import Helper
from Test_data import data
import time

if __name__=="__main__":

    # Activate Chrome browser
    helper_obj=Helper()
    browser=helper_obj.my_browser()

    # Search for phrase
    search_page=DuckDuck_Search_page(browser)
    helper_obj.navigate_to_page(browser)
    search_page.search(data.phrase)
    time.sleep(2)

    #Verify the results appear
    result_page=DuckDuck_result(browser)
    assert result_page.link_div_count()>0, "No Result"
    assert result_page.search_input_value() ==data.phrase, "Search result is incorrect in result search"
    print(f"Seach field contians the same {data.phrase}.")
    time.sleep(3)  

    #save a screenshot
    result_page.save_screenshot("Positive data.png")
   
    #Close the browser
    helper_obj.close_browser(browser)
    print("The test is passed")