import logging
from selenium import webdriver
import test_data


def setup_logger():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        filemode="w+",
        filename="app.log",
        encoding="utf-8",
    )


class Helper:
    def browser(self):
        logging.info("Launching Chrome WebDriver")
        browser = webdriver.Chrome()
        browser.maximize_window()
        return browser

    def navigate_to_page(self, browser, target_url=None):
        destination = target_url if target_url is not None else test_data.url
        logging.info(f"Navigating to {destination}")
        browser.get(destination)

    def close_browser(self, browser):
        if browser:
            logging.info("Closing Chrome WebDriver")
            browser.quit()