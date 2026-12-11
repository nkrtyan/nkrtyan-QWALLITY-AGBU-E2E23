from selenium import webdriver
from selenium.webdriver.common.by import By
import time



def progress_bar():
    driver = webdriver.Chrome()
    driver.maximize_window()

    driver.get('http://www.uitestingplayground.com/')

    btn_progressbar = driver.find_element(By.CSS_SELECTOR, 'a[href="/progressbar"]')
    btn_progressbar.click()
    btn_start = driver.find_element(By.ID, 'startButton')
    btn_stop = driver.find_element(By.ID, 'stopButton')
    result = driver.find_element(By.ID, 'result')
    
    btn_start.click()
    time.sleep(3)
    btn_stop.click()
    print(result.text)

    duration = 'duration: ' + result.text.split('duration: ')[1]
    print(duration) 


if __name__ == '__main__':
    progress_bar()