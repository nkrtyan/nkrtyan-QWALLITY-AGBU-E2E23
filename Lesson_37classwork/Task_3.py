from selenium import webdriver
from selenium.webdriver.common.by import By
import time


def text_input():
    driver = webdriver.Chrome()
    driver.maximize_window()

    driver.get("http://www.uitestingplayground.com/textinput")

    time.sleep(4)

    text_input_field = driver.find_element(By.ID, "newButtonName")
    dynamic_button = driver.find_element(By.ID, "updatingButton")

    entered_text = "Zara Kayseryan"
    text_input_field.send_keys(entered_text)
    dynamic_button.click()

    time.sleep(5)

    if dynamic_button.text == entered_text:
        print(f'The button text changed to "{entered_text}".')
    else:
        print("The text has not changed.")

    driver.quit()


if __name__ == "__main__":
    text_input()