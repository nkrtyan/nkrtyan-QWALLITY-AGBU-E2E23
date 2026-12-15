import os
import logging

import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

DEFAULT_TIMEOUT = 15


class Helper:
    def __init__(self, browser, test_logger):
        self.browser = browser
        self.test_logger = test_logger

    def _error_with_screenshot(self, message):
        logging.error(message)
        os.makedirs(self.test_logger.screenshot_dir, exist_ok=True)
        self.browser.save_screenshot(f"{self.test_logger.screenshot_dir}/{self.test_logger.test_name}.png")
        allure.attach(
            self.browser.get_screenshot_as_png(),
            name=f"{self.test_logger.test_name}_failure",
            attachment_type=allure.attachment_type.PNG,
        )

    def wait(self, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.browser, timeout)

    def go_to_page(self, url):
        try:
            self.browser.get(url)
            self.test_logger.info(f'Page opened: {url}')
        except Exception as e:
            self._error_with_screenshot(f'Go to page failed: {e}')
            raise

    def is_displayed(self, locator, timeout=DEFAULT_TIMEOUT):
        # wait for the element instead of checking only once
        try:
            self.wait(timeout).until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False

    def submit_click(self, locator):
        try:
            # element_to_be_clickable belongs to expected_conditions, not to the driver
            elem = self.wait().until(EC.element_to_be_clickable(locator))
            elem.click()
            self.test_logger.info(f'Clicked element: {locator}')
        except Exception as e:
            self._error_with_screenshot(f'Submit failed for {locator}: {e}')
            raise

    def find_and_send_keys(self, locator, inp_text):
        try:
            elem = self.wait().until(EC.element_to_be_clickable(locator))
            elem.clear()
            elem.send_keys(inp_text)
        except Exception as e:
            # was self.logger, which does not exist
            self._error_with_screenshot(f"Find and send keys failed for {locator}: {e}")
            raise
