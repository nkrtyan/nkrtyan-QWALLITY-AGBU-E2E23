from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
btn_visibility = driver.find_element(By.CSS_SELECTOR, 'a[href="/visibility"]')
btn_visibility.click()
btn_hide = driver.find_element(By.ID, 'hideButton')
btn_visibility = driver.find_element(By.CSS_SELECTOR, 'a[href="/visibility"]')
btn_hide = driver.find_element(By.ID, 'hideButton')


def visibility():
    
    driver.maximize_window()
    driver.get('http://www.uitestingplayground.com/')

    btn_visibility.click()

    if 'Playground' in driver.page_source:
        btn_hide.click()
        tbody = driver.find_element(By.TAG_NAME, 'tbody')
        buttons = tbody.find_elements(By.TAG_NAME, 'button')
        for button in buttons:
            print(button.is_displayed(), button.text)
            if button.text == 'Overlapped':
                btn_overlapped = driver.find_element(By.ID, 'hidingLayer')
                style = btn_overlapped.get_attribute('style')
                if 'background-color: white' in style: 
                    print('Overlapped Button is hidden')
                else:
                    print('Overlapped Button is visible')
        
    else:
        print(f'{btn_visibility} dosent work')


if __name__ == '__main__':
    visibility()