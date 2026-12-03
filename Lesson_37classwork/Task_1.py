from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
import time

def ui_test():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("http://www.uitestingplayground.com")
    time.sleep(7)
    visible_btn=driver.find_element(By.XPATH,'//a[@href="/visibility"]')
    visible_btn.click()
    time.sleep(7)

    hide_btn=driver.find_element(By.XPATH, "//button[@id='hideButton']")
    hide_btn.click()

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
        found_buttons = driver.find_elements(By.XPATH, button["xpath"])

        if len(found_buttons) == 0:
            print(button["name"], "Removed from UI")
        elif found_buttons[0].is_displayed():
            print(button["name"], "Visible")
        else:
            print(button["name"], "In code only")

    driver.quit()


if __name__ == "__main__":
    ui_test()
    
    