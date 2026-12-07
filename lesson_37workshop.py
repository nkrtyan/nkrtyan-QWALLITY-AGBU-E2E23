from selenium import webdriver
from selenium.webdriver.common.by import By

def check_visibility():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)

    driver.get("http://www.uitestingplayground.com/")
    driver.find_element(By.LINK_TEXT, "Visibility").click()
    driver.find_element(By.ID, "hideButton").click()

    buttons_locator = [
        "removedButton",
        "zeroWidthButton",
        "overlappedButton",
        "transparentButton",
        "invisibleButton",
        "notdisplayedButton",
        "offscreenButton",
    ]

    for btn_id in buttons_locator:
        if btn_id == "removedButton":
            if len(driver.find_elements(By.ID, btn_id)) == 0:
                print(btn_id, "hidden")
            else:
                print(btn_id, "not hidden")
        elif btn_id == "overlappedButton":
            layer = driver.find_element(By.ID, "hidingLayer")
            if layer.get_attribute("style"): 
                print(btn_id, "hidden")
            else:
                print(btn_id, "not hidden")
        elif btn_id == "transparentButton":
            element = driver.find_element(By.ID, btn_id)
            btn_style = element.get_attribute("style")
            if "opacity: 0" in btn_style:
                print(btn_id, "hidden")
            else:
                print(btn_id, "not hidden")
        elif btn_id == "offscreenButton":
            element = driver.find_element(By.ID, btn_id)
            btn_class = element.get_attribute("class")
            if "offscreen" in btn_class:
                print(btn_id, "hidden")
            else:
                print(btn_id, "not hidden")
        else:
            element = driver.find_element(By.ID, btn_id)
            if not element.is_displayed():
                print(btn_id, "hidden")
            else:
                print(btn_id, "not hidden")

    driver.quit()

def check_progress_bar():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)

    driver.get("http://www.uitestingplayground.com/")
    driver.find_element(By.LINK_TEXT, "Progress Bar").click()
    driver.find_element(By.ID, "startButton").click()

    while True:
        bar_text = driver.find_element(By.ID, "progressBar").text
        if bar_text == "75%":
            driver.find_element(By.ID, "stopButton").click()
            break
        else:
            pass

    duration = driver.find_element(By.ID, "result").text
    print(duration)

    driver.quit()

def check_text_input():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    
    driver.get("http://www.uitestingplayground.com/")
    driver.find_element(By.LINK_TEXT, "Text Input").click()

    entered_text = "Varditer and Ani"
    input_box = driver.find_element(By.ID, "newButtonName")
    input_box.send_keys(entered_text)
    driver.save_screenshot("lesson_37workshop.png")

    button = driver.find_element(By.ID, "updatingButton")
    button.click()

    if button.text == entered_text:
        print("Match:", button.text)
    else:
        print("Does not match:", button.text)

    driver.quit()


if __name__ == "__main__":
    check_visibility()
    check_progress_bar()
    check_text_input()