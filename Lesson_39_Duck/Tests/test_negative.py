from Lesson_39_Duck.Test_Data import data
import time


def test_search_with_special_characters(browser, search_page, result_page):
    browser.get(data.url)
    search_page.search(data.input_text)
    time.sleep(5)

    assert result_page.no_result_found() > 0, "No results message not found"
