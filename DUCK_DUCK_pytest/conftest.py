import logging
import os
from datetime import datetime

import pytest
from selenium import webdriver

# Headless by default (Azure agents have no display).
# To see the browser locally:  $env:HEADLESS="false"  (PowerShell)
HEADLESS = os.getenv("HEADLESS", "true").lower() != "false"


@pytest.fixture()
def browser():
    options = webdriver.ChromeOptions()
    if HEADLESS:
        options.add_argument('--headless=new')
    options.add_argument('--window-size=1920,1080')
    # needed to run Chrome on Azure hosted agents
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')

    try:
        driver = webdriver.Chrome(options=options)
    except Exception as e:
        logging.error(f'Failed to set up driver: {e}')
        raise
    try:
        yield driver
    finally:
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

    # used by lib/helper.py to save a screenshot under logs_<date>/screenshots/<test_name>.png on failure
    logging.test_name = test_name
    logging.screenshot_dir = f"{logs_dir}/screenshots"

    logging.info(f"{test_name} is started")
    yield logging
    logging.info(f"{test_name} is finished")
