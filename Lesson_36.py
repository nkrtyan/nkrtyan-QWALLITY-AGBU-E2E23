from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import logging
import time

logging.basicConfig(
    level=logging.INFO,      
    format='%(asctime)s ___ [%(levelname)s] ____%(message)s',
    datefmt='%d-%m-%Y %H:%M:%S', 
    filename='Web.log', 
    filemode='a+',  
	encoding='utf-8' 

)

def lets_code():
      
    driver=webdriver.Chrome()
    driver.maximize_window()

    driver.get("https://www.letskodeit.com/practice")

    open_tab = driver.find_element(By.CSS_SELECTOR, '#opentab, #_blank')
    logging.info(f"Tab was opend")
    open_tab.click()
    
    driver.execute_script("window.open('')")
    
    if len(driver.window_handles) > 1:
        logging.info(f"Tab opened successfully")
        before = driver.window_handles[0]
        after = driver.window_handles[1]
        driver.switch_to.window(after)  # driver.get("https://www.letskodeit.com/courses")
        logging.info(f"{after} Tab switched successfully")
        print(driver.title)   
    else:
        logging.error(f"Tab wasnt open:")
        
    if driver.window_handles[1]:
        select_element = Select(driver.find_element(By.NAME, 'categories'))
        time.sleep(3)
        select_element.select_by_index(5)
        logging.info(f"element selected successfully")
        time.sleep(5)
        print(driver.title)
        driver.save_screenshot("Screenshot_Selenium_WebDriver.png")
        if driver.save_screenshot("Screenshot_Selenium_WebDriver.png"):
            logging.info("Screenshot created successfully")
        else:
            logging.error("Failed to create screenshot")
            time.sleep(5)
    else:
        print("we arnt in current page")
        return

    driver.quit()
    logging.info(f"Driver closed successfully")
    
    
if __name__=="__main__":
    lets_code()
    logging.basicConfig()