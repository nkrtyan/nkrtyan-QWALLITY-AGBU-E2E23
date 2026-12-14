import pytest

from Lesson_39_Duck.helper import Helper
from Lesson_39_Duck.Pages.search import DuckDuckGoSearchPage
from Lesson_39_Duck.Pages.result import DuckDuckGoResultPage


@pytest.fixture
def browser():
    helper = Helper()
    driver = helper.my_browser()
    yield driver
    helper.close_browser(driver)


@pytest.fixture

def search_page(browser):
    return DuckDuckGoSearchPage(browser)


@pytest.fixture

def result_page(browser):
    return DuckDuckGoResultPage(browser)
