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
    search_page.search(data.neg_phrase)
    time.sleep(2)

    #Verify the results appear
    result_page=DuckDuck_result(browser)
    assert result_page.link_div_count()==0, "Expected 0 results, but links were found"
    assert "No results found" in result_page.no_result_text(), "No-result message was not displayed"
    time.sleep(3)
    result_page.save_screenshot("Negative data.png")
    
    
    #Close the browser
    helper_obj.close_browser(browser)
    print("Negative test passed: 'No results found' displayed as expected.")