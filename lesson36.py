import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://www.letskodeit.com/practice")
   
    open_tab = driver.find_element(By.ID, "opentab")
    open_tab.click()
   
    driver.switch_to.window(driver.window_handles[1])        
  
    dropdown = driver.find_element(By.NAME, "categories")
    dropdown.click()
    
    Select(dropdown).select_by_visible_text("Selenium WebDriver")    

    driver.save_screenshot("selenium_webdriver.png")
    print("Test finished successfully. ")
except Exception as e:
    print(f"Test failed: {e}")
finally: 
    driver.quit()
