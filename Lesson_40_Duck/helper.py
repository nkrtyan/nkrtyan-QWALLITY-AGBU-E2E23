
import os
import logging

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Helper:

    def __init__(self, driver, test_logger):
        self.driver = driver
        self.test_logger = test_logger

    def _error_with_screenshot(self, message):

        self.test_logger.error(message)

        os.makedirs(
            self.test_logger.screenshot_dir,
            exist_ok=True
        )

        self.driver.save_screenshot(
            f"{self.test_logger.screenshot_dir}/"
            f"{self.test_logger.test_name}.png"
        )

    def go_to_page(self, url):

        try:
            self.driver.get(url)
            self.driver.maximize_window()

        except Exception as e:
            self._error_with_screenshot(
                f"Cannot open page: {e}"
            )
            raise

    def find_and_click(self, loc, timeout=10):

        try:
            element = WebDriverWait(
                self.driver, timeout
            ).until(
                EC.element_to_be_clickable(loc)
            )

            element.click()

            self.test_logger.info(
                f"Clicked element: {loc}"
            )

        except Exception as e:
            self._error_with_screenshot(
                f"Click failed: {e}"
            )
            raise

    def find_and_send_keys(
        self, loc, text, timeout=10
    ):

        try:
            element = WebDriverWait(
                self.driver, timeout
            ).until(
                EC.visibility_of_element_located(loc)
            )

            element.clear()
            element.send_keys(text)

            self.test_logger.info(
                f"Entered text: {text}"
            )

            return element

        except Exception as e:
            self._error_with_screenshot(
                f"Send keys failed: {e}"
            )
            raise

    def get_text(self, loc, timeout=10):

        try:
            element = WebDriverWait(
                self.driver, timeout
            ).until(
                EC.visibility_of_element_located(loc)
            )

            return element.text

        except Exception as e:
            self._error_with_screenshot(
                f"Get text failed: {e}"
            )
            raise
