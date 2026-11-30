from selenium.webdriver.support.ui import Select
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
    driver = None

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
        if driver is not None:
            driver.quit()
            logging.info("Closed browser with alert")

def open_tab():
    setup_logger()
    driver = None

    try:
        logging.info("Opening Chrome browser")
        driver = webdriver.Chrome()
        driver.maximize_window()
        driver.implicitly_wait(10)

        logging.info("Navigating to letskodeit")
        driver.get("https://www.letskodeit.com/practice")

        logging.info("Clicking on Open Tab button")
        driver.find_element(By.ID, "opentab").click()

        window_after = driver.window_handles[1]
        driver.switch_to.window(window_after)
        logging.info(f"Switched to second tab: {driver.title}")

        logging.info("Selecting Category - All")
        select_element = Select(driver.find_element(By.NAME, "categories"))
        select_element.select_by_visible_text("All")

        logging.info("Selecting Selenium Webdriver option")
        driver.find_element(By.PARTIAL_LINK_TEXT, "Selenium WebDriver").click()
        logging.info("Taking screenshot")
        driver.save_screenshot("screen.png")

    except Exception as e:
        logging.error(f"An error occurred: {e}")

    finally:
        if driver is not None:
            driver.quit()
            logging.info("Closed browser with two tabs")

if __name__ == "__main__":
    alert_message()
    open_tab()