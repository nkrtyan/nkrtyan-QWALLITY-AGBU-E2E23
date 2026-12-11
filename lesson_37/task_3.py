from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()

text_input = driver.find_element(By.ID, 'newButtonName')
btn_dynamic = driver.find_element(By.ID, 'updatingButton')
first_text = btn_dynamic.text
btn_textinput = driver.find_element(By.CSS_SELECTOR, 'a[href="/textinput"]')

enter_text = 'Tatev'

def text_input():
    driver.maximize_window()
    driver.get('http://www.uitestingplayground.com/')

    btn_textinput.click()
    text_input.send_keys(enter_text)
    time.sleep(2)
    btn_dynamic.click()
    time.sleep(2)

    if first_text == enter_text:
        print (f'The "{first_text}" value was replaced with "{enter_text}" .')
    else:
        print('The text has not changed to the entered value.')
    
    

if __name__ == '__main__':
    text_input()