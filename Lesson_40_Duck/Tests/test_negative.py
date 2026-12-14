
import time
from selenium.webdriver.common.by import By

from Lesson_40_Duck.helper import Helper
import os
import config
import logging
from Lesson_40_Duck.Pages.result import DuckDuckGoResultPage
from Lesson_40_Duck.Pages.search import DuckDuckGoSearchPage
from Lesson_40_Duck.Test_Data import data


def test_search_with_special_characters(driver, test_logger):
    help_obj = Helper(driver, test_logger)
    result_obj = DuckDuckGoResultPage(driver)
    search_obj = DuckDuckGoSearchPage(driver, test_logger)

    logging.info("test_verify_non_exisitng_search IS STARTED")

    driver.get(config.url)

    search_obj.search(data.input_text)

    time.sleep(3)

    print("PAGE TITLE:", driver.title)
    print("PAGE URL:", driver.current_url)
    print("PAGE TEXT:", driver.find_element(By.TAG_NAME, "body").text)

    driver.save_screenshot("negative_result.png")

    total = result_obj.link_div_count()

    assert total == 0, f"FAIL: {total} results found, expected 0"

    assert result_obj.no_result_found(), \
        "No Result Found Message is not displayed"

    logging.info("PASS: test_verify_non_exisitng_search")
