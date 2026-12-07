from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
import time

def test_duration():
    # 1. Open Chrome browser
    driver=webdriver.Chrome()
    driver.maximize_window()
    
    # 2.navigate to uitestingplayground
    driver.get("http://www.uitestingplayground.com/")
    time.sleep(5)
    progress_btn=driver.find_element(By.XPATH,"//a[@href='/progressbar']")
    progress_btn.click()

    #3. click on the start button
    start_btn=driver.find_element(By.ID,"startButton")
    start_btn.click()
    time.sleep(5)

    # 4. click on the stop button
    stop_btn=driver.find_element(By.ID,"stopButton")
    stop_btn.click()
    time.sleep(2)

    # 5. print duration    
    result_found=driver.find_element(By.XPATH,"//p[@id='result']")
    result_found.text
    duration = result_found.text.split(", ")[1].strip()
    print(duration)
    
    # 6 close the browser
    driver.quit()

if __name__=="__main__":
    test_duration()
    