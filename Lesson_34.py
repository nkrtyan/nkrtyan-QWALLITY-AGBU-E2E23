import os
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from dotenv import load_dotenv
load_dotenv()



def login_fb():
    driver = webdriver.Chrome()
    driver.maximize_window()
    time.sleep(5)
    driver.get("https://www.facebook.com/")
    username = driver.find_element(By.ID, "_R_c9l6neappb6amH1_") 
    password = driver.find_element(By.ID, "_R_cdl6neappb6amH1_")
    login = driver.find_element(By.XPATH, '//*[@id="login_form"]/div/div[1]/div/div[3]/div/div/div')
    username.send_keys(os.getenv("fb_mail"))
    time.sleep(3)
    password.send_keys(os.getenv("fb_pass"))
    time.sleep(3)
    login.click()
   
    if driver.find_elements(By.XPATH,'//*[@id="mount_0_0_re"]/div/div[1]/div/div[2]/div[1]/a/svg/path[1]'):
        print( "You are logged")
    else: 
        print("Invalid credentials")

    driver.close()


if __name__ == "__main__":
    login_fb()
