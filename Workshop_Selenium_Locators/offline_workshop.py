from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.letskodeit.com/practice")
time.sleep(3)

elements = driver.find_elements(By.LINK_TEXT, "Python Programming Language")
time.sleep(3)

if len(elements) >= 1:
    print(f"{len(elements)} elements are found in DOM.")
else:
    print('0 element is found.')

