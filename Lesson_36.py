from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("[https://www.letskodeit.com/practice](https://www.letskodeit.com/practice)")
driver.find_element(By.ID, 'opentab').click()
driver.switch_to.window(driver.window_handles[1])
driver.switch_to_window

