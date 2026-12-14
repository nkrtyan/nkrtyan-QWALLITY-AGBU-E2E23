from Test_data import data
import os
import logging
import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

class Helper:
    
    def navigate_to_page(self, url, new_window=False):
        try:
            if new_window:
                self.test_logger.info(f'Opening page in a new window:{url}')
                self.driver.execute_script(f"window.open('{url}');")
            else:
                self.test_logger.info(f"Opening page {url}")
                self.driver.get(url)    
        except Exception as e:
            logging.error(f'Navigate to a page failed: {e}')   
            raise  

    def find_and_click(self, loc, timeout=5):
        try:
            elem=WebDriverWait(self.driver, timeout).until(expected_conditions.element_to_be_clickable(loc))
            elem.click()
            self.test_logger.info(f'Clicked element: {loc}')
        except Exception as e:
            logging.error(f'Find and click failed for{loc}: {e}')   
            raise      
                 

    def find_and_send_keys(self, loc, input_text, timeout=5):
        try:
            elem=WebDriverWait(self.driver, timeout).until(expected_conditions.visibility_of_element_located(loc)) 

            elem.send_keys (input_text)
            self.test_logger.info(f'Entered text into the element: {loc}')
        except Exception as e:
            logging.error(f'Find and send keys failed for{loc}: {e}')   
            raise      

    
    def _error_with_screenshot(self, message):
        logging.error(message)
        os.makedirs(self.test_logger.screenshot_dir, exist_ok=True)
        self.driver.save_screenshot(f'{self.test_logger.screenshot_dir}/{self.test_logger.test_name}.png')
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name=f'{self.test_logger.test_name}_failure',
            attachment_type=allure.attachment_type.PNG,
        )
       

