
import pytest
from selenium import webdriver
import logging
import os
from datetime import datetime

from Lesson_40_Duck.helper import Helper
from Lesson_40_Duck.Pages.search import DuckDuckGoSearchPage
from Lesson_40_Duck.Pages.result import DuckDuckGoResultPage


@pytest.fixture
def browser(test_logger):
    driver = None
    try:
        driver = webdriver.Chrome()
        driver.maximize_window()

        helper = Helper(driver, test_logger)

        yield driver

    finally:
        if driver:
            driver.quit()


@pytest.fixture
def search_page(browser, test_logger):
    return DuckDuckGoSearchPage(browser, test_logger)


@pytest.fixture
def result_page(browser):
    return DuckDuckGoResultPage(browser)


@pytest.fixture()
def driver():
    driver = None
    try:
        # Run Chrome in headless mode
        options = webdriver.ChromeOptions()
        options.add_argument('--headless=new')
        options.add_argument('--window-size=1920,1080')

        driver = webdriver.Chrome(options=options)

        # Open a visible browser window and maximize it
        # driver = webdriver.Chrome()
        # driver.maximize_window()

        yield driver

    except Exception as e:
        logging.error(f'Failed to set up driver: {e}')
        raise

    finally:
        if driver:
            driver.quit()


@pytest.fixture()
def test_logger(request):
    today_date = datetime.today().date()
    test_name = request.node.name
    logs_dir = f"logs_{today_date}"

    try:
        os.makedirs(logs_dir, exist_ok=True)
        log_path = f"{logs_dir}/{test_name}.log"

        logging.basicConfig(
            filename=log_path,
            filemode="w+",
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s",
            force=True
        )

    except Exception as e:
        logging.error(f'Failed to set up logger: {e}')
        raise

    # used by helpers.py to save a screenshot under logs_<date>/screenshots/<test_name>.png on failure
    logging.test_name = test_name
    logging.screenshot_dir = f"{logs_dir}/screenshots"

    logging.info(f"{test_name} is started")
    yield logging
    logging.info(f"{test_name} is finished")
