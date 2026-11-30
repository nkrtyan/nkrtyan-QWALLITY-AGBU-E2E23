from selenium import webdriver
from  selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.letskodeit.com/")
time.sleep(4)

elements = driver.find_elements(By.XPATH, "//input[@name='categories']")
if len(elements)>=1:
    print(f"{len(elements)} elements are found in DOM.")
else:
    print('0 elements is found')