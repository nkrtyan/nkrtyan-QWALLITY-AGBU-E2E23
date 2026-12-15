from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from lib.helper import Helper


class BotChallengeError(Exception):
    """DuckDuckGo showed its 'are you a human' challenge instead of results."""


class DuckDuckResultPage(Helper):
    # DuckDuckGo's generated class names change often, so use the stable data-testid attribute
    link_divs = (By.CSS_SELECTOR, 'a[data-testid="result-title-a"]')
    search_input = (By.NAME, "q")
    # contains(., ...) also matches when the text is split across child elements
    no_results_message = (By.XPATH, '//*[contains(normalize-space(.), "No results found for")][not(*[contains(normalize-space(.), "No results found for")])]')
    bot_challenge = (By.XPATH, '//*[contains(text(), "bots use DuckDuckGo too")]')

    def wait_for_results_page(self, timeout=15):
        """Wait until the page shows results, the 'no results' message, or the bot challenge.

        The results are loaded by JavaScript after the search, so counting them right
        after pressing Enter always gives 0. That was why both tests failed.
        """
        try:
            self.wait(timeout).until(
                lambda d: d.find_elements(*self.link_divs)
                or d.find_elements(*self.no_results_message)
                or d.find_elements(*self.bot_challenge)
            )
        except TimeoutException:
            self.test_logger.warning(f"Results page did not finish loading in {timeout}s")

        if self.browser.find_elements(*self.bot_challenge):
            message = ("DuckDuckGo showed a bot check (CAPTCHA) instead of search results, "
                       "so the results cannot be tested from this browser. See the screenshot in logs.")
            self._error_with_screenshot(message)
            raise BotChallengeError(message)

    def link_div_count(self):
        try:
            links = self.browser.find_elements(*self.link_divs)
            self.test_logger.info(f"{len(links)} elements are displayed.")
            return len(links)
        except Exception as e:
            self.test_logger.error(f"Failed to count link divs: {e}")
            raise

    def search_input_value(self):
        try:
            searches = self.browser.find_element(*self.search_input)
            return searches.get_attribute("value")
        except Exception as e:
            self.test_logger.error(f"Failed to get search input value: {e}")
            raise

    def no_results_value(self):
        try:
            messages = self.browser.find_elements(*self.no_results_message)
            if messages:
                return messages[0].text
            return None
        except Exception as e:
            self.test_logger.error(f"Failed to get no results message: {e}")
            raise
