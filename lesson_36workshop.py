from selenium import webdriver
from selenium.webdriver.common.by import By
import logging

def setup_logger():
    logging.basicConfig(
          level=logging.INFO,      
          format='%(asctime)s [%(levelname)s] %(message)s',
          datefmt='%Y-%m-%d %H:%M:%S',
          filemode='w+',
          filename='app.log',
          encoding='utf-8' 
      )
 
def alert_message():

    setup_logger()

    try:
        logging.info("Starting Chrome WebDriver")
        driver = webdriver.Chrome()
        driver.maximize_window()
        driver.get("https://www.letskodeit.com/practice")

        names = "Mariam and Varditer"
        logging.info(f"Sending names: {names} to the search field")
        serach_field = driver.find_element(By.ID, "name")
        serach_field.send_keys(names)
        alert_button = driver.find_element(By.ID, "alertbtn")
        driver.implicitly_wait(10)
        driver.save_screenshot("alert.png")
        logging.info("Clicking the alert button")
        logging.info("Taking a screenshot of the alert")
        alert_button.click()

        alert = driver.switch_to.alert
        alert_text = alert.text
        if names in alert_text:
            logging.info(f"Our names are in the alert")
        else:
            logging.warning(f"Our names are missing from the alert")
        alert.accept()
        logging.info("Alert accepted")
    except Exception as e:
        logging.error(f"An error occurred: {e}")
    finally:
        driver.close()
        logging.info("Chrome WebDriver closed")

if __name__ == "__main__":
    alert_message()