from selenium import webdriver
from datetime import datetime
import pytest
import logging
import os


@pytest.fixture
def browser():
    driver = None
    try:
        options = webdriver.ChromeOptions()
        if os.getenv("TF_BUILD"):  # set automatically in Azure Pipelines
            options.add_argument('--headless=new')
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            driver = webdriver.Chrome(options=options)
        else:
            driver = webdriver.Chrome(options=options)
            driver.maximize_window()
        yield driver
    except Exception as e:
        logging.error(f'Failed to set up driver: {e}')
        raise
    finally:
        if driver:
            driver.quit()


@pytest.fixture
def logging_setup(request):
    today_date = datetime.today().date()
    test_name = request.node.name
    log_dir = f'logs_{today_date}'

    try:
        os.makedirs(log_dir, exist_ok=True)
        log_path = os.path.join(log_dir, f"{test_name}.log")

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s ---- %(levelname)s ----- %(message)s",
            datefmt="%d-%m-%Y %H:%M:%S",
            filename=log_path,
            filemode="a+",
            encoding="utf-8",
            force=True)
    except Exception as e:
        logging.error(f'Failed to set up logger: {e}')
        raise

    logging.test_name = test_name
    logging.screenshot_dir = f'{log_dir}/screenshots'

    logging.info(f'{test_name} is started')
    yield logging
    logging.info(f'{test_name} is finished')