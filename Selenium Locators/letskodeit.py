from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import time
from faker import Faker
import logging

logging.basicConfig(
    filename="Selenium Locators/workshop_sel_locator.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8"
)

def letskodeit():
    elements_dict = {
        "Benz Radio Button": (By.CSS_SELECTOR, "input#benzradio"),
        "Honda Checkbox": (By.CSS_SELECTOR, "input#hondacheck"),
        "Open Tab Button": (By.CSS_SELECTOR, "a#opentab"),
        "Orange or Peach Option": (By.XPATH, "//select[@id='multiple-select-example']/option[@value='orange' or @value='peach']"),
        "Show Button": (By.CSS_SELECTOR, "input#show-textbox"),
        "Hide/Show Input": (By.CSS_SELECTOR, "input#displayed-text"),
        "Enter Your Name Input": (By.CSS_SELECTOR, "input#name"),
        "Mouse Hover Legend": (By.XPATH, "//legend[text()='Mouse Hover Example']"),
        "Python Programming Language": (By.XPATH, "//table[@id='product']//td[text()='Python Programming Language']"),
    }

    found_count = 0
    logging.info("The list of found attributes.")
    for name, (by_type, selector) in elements_dict.items():
        elements = driver.find_elements(by_type, selector)
        if elements:
            found_count += 1
            logging.info(f"Name: {name}")
        else:
            logging.error(f"Not found: {name}")
            driver.save_screenshot(f"Selenium Locators/missing_{name}.png")
            logging.warning(f"Screenshot saved for: {name}")

    logging.info(f"Total elements found: {found_count}")

    # Alert attr
def alert_attr():
    fake = Faker()
    random_name = fake.name()  

    text_inp = driver.find_element(By.NAME, "enter-name")
    alert_btn = driver.find_element(By.ID, "alertbtn")

    text_inp.send_keys(random_name)
    time.sleep(2)
    alert_btn.click()
    time.sleep(2) 

    alert_window = driver.switch_to.alert
    alert_text = alert_window.text  

    alert_window.accept()  

    if random_name in alert_text:
        logging.info(f"The alert was successfully verified. The text: '{alert_text}'")
        return True
    else:
        driver.save_screenshot("Selenium Locators/alert_error_screen.png")
        logging.error(f"The name was not found in the Alert. The screenshot was saved.")
        return False

def click_open_tab():
    open_tab_btn = driver.find_element(By.ID, "opentab")
    open_tab_btn.click()

    wait = WebDriverWait(driver, 10)
    wait.until(EC.number_of_windows_to_be(2))

    #/courses page
    driver.switch_to.window(driver.window_handles[1])

    #Category dropdown->Selenium WebDriver
    category_dropdown = wait.until(
        EC.presence_of_element_located((By.NAME, "categories"))
    )
    select = Select(category_dropdown)
    select.select_by_visible_text("Selenium WebDriver")

    wait.until(EC.url_contains("category/selenium-webdriver"))
    time.sleep(5) 

    driver.save_screenshot("Selenium Locators/selenium_webdriver_courses.png")
    logging.info("The Selenium WebDriver category page opened, and the screenshot was saved.")


if __name__ == "__main__":
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.set_page_load_timeout(15)
    driver.get("https://www.letskodeit.com/practice")
    
    letskodeit()
    alert_attr()
    click_open_tab()
    
    driver.quit()