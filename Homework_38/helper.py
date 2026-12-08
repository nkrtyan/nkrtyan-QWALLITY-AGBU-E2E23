import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler("test_execution.log", mode="a", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

class Helper:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.logger = logging.getLogger(self.__class__.__name__)

    def open_url(self, url):
        self.logger.info(f"Opening URL: {url}")
        self.driver.get(url)

    def find_element(self, locator):
        self.logger.debug(f"Finding element: {locator}")
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.logger.info(f"Clicking element: {locator}")
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def write_text(self, locator, text):
        self.logger.info(f"Typing text '{text}' into {locator}")
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_input_value(self, locator):
        element = self.find_element(locator)
        value = element.get_attribute("value")
        self.logger.info(f"Current value inside search input: '{value}'")
        return value

    def get_title(self):
        title = self.driver.title
        self.logger.info(f"Current page title: '{title}'")
        return title
