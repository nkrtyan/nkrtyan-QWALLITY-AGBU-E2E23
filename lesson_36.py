# Task1
# from selenium import webdriver
# from selenium.webdriver.common.by import By


# def data_list(driver):

#     benz = driver.find_elements(By.ID, "benzradio") 
#     honda = driver.find_elements(By.ID, "hondacheck")
#     opentab = driver.find_elements(By.XPATH, '//*[@id="opentab"]')
#     orange = driver.find_elements(By.XPATH, "//select[@id='multiple-select-example']/option[@value='orange']")
#     peach = driver.find_elements(By.XPATH, "//select[@id='multiple-select-example']/option[@value='peach']")
#     show = driver.find_elements(By.ID, "show-textbox") 
#     show_hide = driver.find_elements(By.NAME, "show-hide")
#     enter_name = driver.find_elements(By.NAME, "enter-name") 
#     mouse_hover = driver.find_elements(By.ID, "mousehover") 
#     course_name = driver.find_elements(By.CLASS_NAME,"course-name")              

#     return [benz,honda,opentab,orange,peach,show,show_hide,enter_name,mouse_hover,course_name ]

# def lacator_count(data_list):
#     driver = webdriver.Chrome()
#     driver.maximize_window()
#     driver.get("https://www.letskodeit.com/practice")
    
#     count = 0
#     for i in data_list(driver):
#         count += len(i)
#     print(count)

# if __name__ == '__main__':
#     lacator_count(data_list)

# Task2
import pyautogui
import subprocess
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def alert_check():
    driver = webdriver.Chrome()
    driver.maximize_window()

    driver.get("https://www.letskodeit.com/practice")
    alert_input = driver.find_element(By.ID, "name") 
    text = "ZarTatIz"
    alert_input.send_keys(text)
    time.sleep(3)
    alert_button = driver.find_element(By.ID, "alertbtn") 
    alert_button.click()

    alert_icone = driver.switch_to.alert
    print('alert_icone', alert_icone.text)

    if text == alert_icone.text :
        print(f'I finded {text} in {alert_icone.text}' )
    else:
        print('Text not found:', text)
        time.sleep(1)
        # driver.save_screenshot("a.png")
        # subprocess.run(['screencapture', '-x', 'a.png'])
        pyautogui.screenshot().save('ghg.png')
       
    alert_icone.accept()
    driver.quit()       

if __name__ == '__main__':
    alert_check()


