import os
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
load_dotenv()


def open_python():
    # if browser == 'chrome':
    #     driver = webdriver.Chrome()

    #     elif browser == 'safari':
    
    driver = webdriver.Safari()
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get('https://www.python.org/')

    text = driver.find_element(By.ID, 'id-search-field')
    time.sleep(5)
    text.send_keys('VHGGHJHJK')


    button = driver.find_element(By.ID, 'submit')
    button.click()

    if "No results found." in driver.page_source:
        print('No results found. in the page')
    

if __name__ == '__main__':
    open_python('chrome')






