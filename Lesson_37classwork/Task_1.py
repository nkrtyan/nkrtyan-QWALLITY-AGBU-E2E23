from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time

def ui_test():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("http://www.uitestingplayground.com")
    time.sleep(3)
    visible_btn=driver.find_element(By.XPATH,'//a[@href="/visibility"]')
    visible_btn.click()
    time.sleep(3)

    hide_btn=driver.find_element(By.XPATH, "//button[@id='hideButton']")
    

    buttons = [
    {
        "name": "Removed",
        "xpath": "//button[@id='removedButton']"
    },
    {
        "name": "Zero Width",
        "xpath": "//button[@id='zeroWidthButton']"
    },
    {
        "name": "Overlapped",
        "xpath": "//button[@id='overlappedButton']"
    }
    ]

    for button in buttons:
        found_buttons=button["xpath"]
        print(found_buttons)

        hide_btn.click()
        if found_buttons not in driver.find_elements(By.TAG_NAME,"button"):
            print("not visible")

        driver.quit()

if __name__ == "__main__":
    ui_test()
    
    