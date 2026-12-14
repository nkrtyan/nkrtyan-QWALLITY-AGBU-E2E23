from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging
import time


locators_list = [
                (By.ID, "hideButton"), 
                (By.ID, "removedButton"), 
                (By.ID, "zeroWidthButton"), 
                (By.ID, "overlappedButton"), 
                (By.ID, "transparentButton"),
                (By.ID, "invisibleButton"),
                (By.ID, "notdisplayedButton"),
                (By.ID, "offscreenButton")
                ]
            


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time


locators_list = [
    (By.ID, "hideButton"),
    (By.ID, "removedButton"),
    (By.ID, "zeroWidthButton"),
    (By.ID, "overlappedButton"),
    (By.ID, "transparentButton"),
    (By.ID, "invisibleButton"),
    (By.ID, "notdisplayedButton"),
    (By.ID, "offscreenButton")
]


def ui_testing_playground(locators_list):

    driver = webdriver.Chrome()
    driver.maximize_window()

    wait = WebDriverWait(driver, 20)

    driver.get('http://www.uitestingplayground.com/')

    time.sleep(5)

    visibility_btn = driver.find_element(By.LINK_TEXT, "Visibility")
    visibility_btn.click()

    time.sleep(3)

    print(driver.title)


    hide_button = driver.find_element(By.ID, "hideButton")
    hide_button.click()

    print("Hide button clicked")

    time.sleep(2)

  
    for locator in locators_list:

        try:
            button = driver.find_element(*locator)

            if button.get_attribute("id") == "hideButton":
                print("Hide button is still visible")

            elif button.get_attribute("id") == "removedButton":
                print("Removed button still exists")

            elif button.get_attribute("id") == "zeroWidthButton":
                if button.size["width"] == 0:
                    print("ZeroWidth button is hidden")
                else:
                    print("ZeroWidth button is not hidden")

            elif button.get_attribute("id") == "overlappedButton":
                hiding_layer = driver.find_elements(
                    By.CSS_SELECTOR, "div#hidingLayer"
                )

                if hiding_layer:
                    print("Overlapped button is covered")
                else:
                    print("Overlapped button is not covered")

            elif button.get_attribute("id") == "transparentButton":
                if not button.is_displayed():
                    print("Transparent button is hidden")
                else:
                    print("Transparent button is visible")

            elif button.get_attribute("id") == "invisibleButton":
                if not button.is_displayed():
                    print("Invisible button is hidden")
                else:
                    print("Invisible button is visible")

            elif button.get_attribute("id") == "notdisplayedButton":
                if not button.is_displayed():
                    print("Notdisplayed button is hidden")
                else:
                    print("Notdisplayed button is visible")

            elif button.get_attribute("id") == "offscreenButton":
                if not button.is_displayed():
                    print("Offscreen button is hidden")
                else:
                    print("Offscreen button is visible")

        except:
            print(f"{locator[1]} is not found")

    driver.quit()




 
    
    
def progress():
    
     driver=webdriver.Chrome()
     driver.maximize_window()
        
     wait = WebDriverWait(driver, 20)
     
     
     try:
        
         driver.get("http://www.uitestingplayground.com/")
         time.sleep(5)

         progress_bar = driver.find_element(By.XPATH, "//a[@href='/progressbar']")
         progress_bar.click()
         start_btn = driver.find_element(By.ID, "startButton")
         start_btn.click()
         time.sleep(3)
         stop_btn = driver.find_element(By.ID, 'stopButton')
         stop_btn.click()
         time.sleep(3)
         result = driver.find_element(By.ID, "result").text
         driver.save_screenshot("screen_progress_bar.png")
         print(f"Progress bar test passed successfully, the result: {result}!")

     except Exception as e:
        print(f"Progress bar faild: {e} ")    



def text_input():
    try:
        driver.get("http://www.uitestingplayground.com/")
        time.sleep(5)

        text_input_btn = driver.find_element(By.XPATH, "//a[@href='/textinput']")
        text_input_btn.click()

        text = "testing text"
        new_text_btn = driver.find_element(By.ID, "newButtonName")
        new_text_btn.send_keys(text)

        updating_btn = driver.find_element(By.ID, "updatingButton")
        updating_btn.click()

        updated_text = updating_btn.text

        if updated_text == text:
            print(f"The button text: '{updated_text}' is the same as entered text: '{text}'")
        else:
            print(f"The button text: '{updated_text}' is not the same as entered text: '{text}'")

    except Exception as e:
        print(f"Text input failed: {e}")




if __name__ == "__main__":



 driver = webdriver.Chrome()
 driver.maximize_window()

 ui_testing_playground(locators_list)
 progress()
 text_input()

 driver.quit()
        
        



            
            
        
  