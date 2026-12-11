import logging
import pytest
from DUCK_DUCK.helper import Helper


@pytest.fixture
def helper():
    return Helper()


@pytest.fixture
def browser(helper):
    driver = helper.my_browser()
    yield driver
    helper.close_browser(driver)