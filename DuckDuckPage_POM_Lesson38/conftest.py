import pytest
import logging
from Lib import Helper


@pytest.fixture
def helper():
    return Helper()


@pytest.fixture
def logging_setup():
    logging.basicConfig(
        level=logging.INFO,
        filename="app.log",
        format="%(asctime)s - %(levelname)s: %(message)s",
        filemode="w",
        datefmt="%Y-%m-%d %H:%M:%S",
        force=True
    )


@pytest.fixture
def browser(helper, logging_setup):
    driver = helper.my_browser()

    yield driver

    helper.close_browser(driver)