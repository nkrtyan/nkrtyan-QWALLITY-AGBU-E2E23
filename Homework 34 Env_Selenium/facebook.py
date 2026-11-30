from selenium import webdriver
from selenium.webdriver.common.by import By
import os
import time
import logging
from log import log_func
import requests


def login_test(username, password):

    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        driver.get("https://www.facebook.com")

        username_field = driver.find_element(By.NAME, "email")
        password_field = driver.find_element(By.NAME, "pass")
        submit = driver.find_element(By.XPATH, '//*[@id="login_form"]/div/div[1]/div/div[3]/div/div/div')

        username_field.send_keys(username)
        password_field.send_keys(password)

        time.sleep(3)

        submit.click()
        time.sleep(4) # FIX, no need so much time to stop the script

            
        logging.info("Login attempt submitted.")
        print("Login attempt submitted.")

    except requests.RequestException as e:
        print(e) 
        logging.info("Error occurs %s. Retrying... ", e)
            
    driver.close()
# Nel, the other part is correct










