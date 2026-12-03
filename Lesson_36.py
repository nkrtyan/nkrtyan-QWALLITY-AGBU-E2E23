import os
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from dotenv import load_dotenv
load_dotenv()



def alert_check():
    driver = webdriver.Chrome()
    driver.maximize_window()

    driver.get("https://www.letskodeit.com/practice")
    alert_input = driver.find_element(By.ID, "name") 
    text = "ZarTatIz"
    alert_input.send_keys(text)
    time.sleep(3)
    alert_button = driver.find_element(By.ID, "alertbtn") 
    alert_button.click()
    time.sleep(3)

    alert = driver.switch_to.alert

    if alert.text == text:
       print(alert.text)
    else:
        driver.save_screenshot("a.png")

    alert.accept()
    driver.quit()
    


if __name__ == "__main__":
    alert_check()




