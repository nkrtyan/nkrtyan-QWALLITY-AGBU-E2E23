from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
import time

def test_text_input():
    # 1. Open Chrome browser
    driver=webdriver.Chrome()
    driver.maximize_window()
    
    # 2.navigate to uitestingplayground
    driver.get("http://www.uitestingplayground.com/")
    time.sleep(5)

    # 3. Click on text input
    txt_input=driver.find_element(By.XPATH, "//a[@href='/textinput']")
    txt_input.click()

    # 4. Enter any text
    any_txt=driver.find_element(By.XPATH, "//input[@id='newButtonName']")
    txt="AKS"
    any_txt.send_keys(txt)
    time.sleep(3)

    # 5.click on Button that should change
    update_btn=driver.find_element(By.XPATH, "//button[@id='updatingButton']")
    update_btn.click()
    time.sleep(3)

    #6. check the button update
    if txt == update_btn.text:
        print(True)
    else:
        print(False)    
    #7. close the browser
    driver.quit()

if __name__=="__main__":
    test_text_input()