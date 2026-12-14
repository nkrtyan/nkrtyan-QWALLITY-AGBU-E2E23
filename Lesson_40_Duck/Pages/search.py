
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from Lesson_40_Duck.helper import Helper


class DuckDuckGoSearchPage(Helper):

    search_input = (
        By.CSS_SELECTOR,
        "textarea[name='q'], input[name='q']"
    )

    def search(self, input_text):

        search_field = self.find_and_send_keys(
            self.search_input,
            input_text
        )

        search_field.send_keys(Keys.ENTER)

        self.test_logger.info(
            f"Search submitted: {input_text}"
        )
