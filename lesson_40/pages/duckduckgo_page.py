from lib.helpers import Helper
import config


class DuckDuckGoPage(Helper):

    def open_duckduckgo_page(self):
        try:
            self.go_to_page(config.duckduckgo_url, new_window=True)
            self.switch_window(1)
            self.test_logger.info('Opened DuckDuckGo page')
        except Exception as e:
            self.test_logger.error(f'Open DuckDuckGo page failed: {e}')
            raise