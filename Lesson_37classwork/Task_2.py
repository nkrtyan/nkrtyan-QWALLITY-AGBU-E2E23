from selenium import webdriver
from selenium.webdriver.common.by import By
import time


def ui_test():
    driver = webdriver.Chrome()
    driver.maximize_window()

    driver.get("http://www.uitestingplayground.com/")
    time.sleep(5)

    progress_btn = driver.find_element(By.XPATH, "//a[@href='/progressbar']")
    progress_btn.click()

    start_btn = driver.find_element(By.ID, "startButton")
    start_btn.click()
    time.sleep(3)

    stop_btn = driver.find_element(By.ID, "stopButton")
    stop_btn.click()
    time.sleep(5)

    result_text = driver.find_element(By.XPATH, "//p[@id='result']").text
    duration = result_text.partition("duration:")[2].strip()
    print("Duration:", duration)

    driver.quit()


if __name__ == "__main__":
    ui_test()