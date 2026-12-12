import pytest
from helper import Helper, setup_logger


@pytest.fixture(scope="session", autouse=True)
def configure_logging():
    setup_logger()


@pytest.fixture
def helper():
    return Helper()


@pytest.fixture
def browser(helper):
    driver = helper.browser()
    helper.navigate_to_page(driver)
    yield driver
    helper.close_browser(driver)