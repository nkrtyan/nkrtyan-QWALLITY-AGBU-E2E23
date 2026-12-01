import time 
from selenium import webdriver
from selenium.webdriver.common.by import By

locators = {
    "Visibility_link": (By.XPATH, "//a[@href='/visibility']"),
    "Hide_button": (By.ID, "hideButton"), 
    "Removed_button": (By.ID, "removedButton"),
    "Zero_width_button": (By.ID, "zeroWidthButton"),
    "Overlapped_button": (By.ID, "overlappedButton"),
    "Opacity_button": (By.ID, "transparentButton"),
    "Visibility_hidden_button": (By.ID, "invisibleButton"),
    "Display_none_button": (By.ID, "notdisplayedButton"),
    "Offscreen_button": (By.ID, "offscreenButton"),

    "Progress_link": (By.XPATH, "//a[@href='/progressbar']"),
    "Start_button": (By.ID, "startButton"),
    "Stop_button": (By.ID, "stopButton"),
    "Result_label": (By.ID, "result"),

    "Text_input_link": (By.XPATH, "//a[@href='/textinput']"),
    "Text_field": (By.ID, "newButtonName"),
    "Updating_button": (By.ID, "updatingButton")
}


def visibility_test(locators):
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    try:
        driver.get("http://www.uitestingplayground.com/")
        time.sleep(2)
        driver.find_element(*locators["Visibility_link"]).click()
        time.sleep(2)
        driver.find_element(*locators["Hide_button"]).click()
        time.sleep(2)
        assert len(driver.find_elements(*locators["Removed_button"])) == 0
        assert "zerowidth" in driver.find_element(*locators["Zero_width_button"]).get_attribute("class")
        assert "opacity: 0" in driver.find_element(*locators["Opacity_0_button"]).get_attribute("style")
        assert "visibility: hidden" in driver.find_element(*locators["Visibility_hidden_button"]).get_attribute("style")
        assert "display: none" in driver.find_element(*locators["Display_none_button"]).get_attribute("style")
        assert "offscreen" in driver.find_element(*locators["Offscreen_button"]).get_attribute("class")
        print("Buttons are hidden")
        print("Visibility test passed")
    except Exception as e:
        print(f"Visibility test failed: {e}")
    finally:
        driver.quit()


def progress_bar_test(locators):
    driver = webdriver.Chrome()
    driver.maximize_window()
    try:
        driver.get("http://uitestingplayground.com/")
        time.sleep(2)
        driver.find_element(*locators["Progress_link"]).click()
        time.sleep(2)
        driver.find_element(*locators["Start_button"]).click()
        time.sleep(5)
        driver.find_element(*locators["Stop_button"]).click()
        time.sleep(1)

        result = driver.find_element(*locators["Result_label"]).text
        print(result)
    finally:
        driver.quit()


def test_input_text(locators):
    driver = webdriver.Chrome()
    driver.maximize_window()
    try:
        driver.get("http://uitestingplayground.com/")
        time.sleep(2)
        driver.find_element(*locators["Text_input_link"]).click()
        time.sleep(2)

        text = "Workshop_MIM"
        driver.find_element(*locators["Text_field"]).send_keys(text)
        driver.find_element(*locators["Updating_button"]).click()
        time.sleep(1)

        assert driver.find_element(*locators["Updating_button"]).text == text
        print("Text input test passed")
    finally:
        driver.quit()


if __name__ == "__main__":
    visibility_test(locators)
    progress_bar_test(locators)
    test_input_text(locators)
