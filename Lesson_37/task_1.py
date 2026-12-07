from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

locators={ "visibl_btn":(By.XPATH,"//a[@href='/visibility']"),
           "hide_btn":(By.XPATH, "//button[@id='hideButton']")
            } 
buttons_to_check={"remove_elem_btn":(By.XPATH, "//button[@id='removedButton']"),
            "zero_btn":(By.XPATH,"//button[@id='zeroWidthButton']"),
            "overlapped_btn":(By.XPATH,"//button[@id='overlappedButton']"),
            "opacity_btn":(By.XPATH,"//button[@id='transparentButton']"),
            "visib_hidden_btn":(By.XPATH, "//button[@id='invisibleButton']"),
            "display_none_btn":(By.XPATH, "//button[@id='notdisplayedButton']"),
            "offscreen_btn":(By.XPATH, "//button[@id='offscreenButton']")
            }

def test_visiblility():
    # 1. Open Chrome browser
    driver=webdriver.Chrome()
    driver.maximize_window()
    driver.set_page_load_timeout(20)

    # 2.navigate to uitestingplayground 
    driver.get("http://www.uitestingplayground.com/")
    time.sleep(5)

    # 3. click on visibility button
    visibl_btn=driver.find_element(*locators["visibl_btn"])
    visibl_btn.click()

    # 4.click on Hide button
    hide_btn=driver.find_element(*locators["hide_btn"])
    hide_btn.click()

    # 5.cheking all the buttons are hidden and what attribute they got
   
    for name, locator in buttons_to_check.items():
        elements = driver.find_elements(*locator)
        if elements:
            btn = elements[0]
            btn_id = btn.get_attribute("id")

            if btn.get_attribute("style"):
                print(f"{name} style -> {btn.get_attribute('style')}")

            if btn.get_attribute("class"):
                print(f"{name} class -> {btn.get_attribute('class')}")

            if not btn.is_displayed():
                print(True) 
            else: 
                print("It is displayed, but overwritten")
            
        else:
                print(f"{name} is removed")

    #6. close the browser
    driver.quit()

if __name__=="__main__":
    test_visiblility()       