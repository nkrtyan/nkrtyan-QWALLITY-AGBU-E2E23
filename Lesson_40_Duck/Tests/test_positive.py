
from Lesson_40_Duck.Test_Data import data


def test_search_pandas(browser, search_page, result_page):
    browser.get(data.url)

    search_page.search(data.input_text1)

    assert result_page.link_div_count() > 0, "No results found"

    assert result_page.search_input_value() == data.input_text1, (
        "Searched phrase is incorrect in result searched field"
    )
