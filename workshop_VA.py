import time 
from selenium import webdriver
from selenium.webdriver.common.by import By

BASE_URL = "https://uitestingplayground.com/"

hide_btn = (By.ID, "hideButton")
remove_btn = (By.ID, "removedButton")
zeroWidth_btn = (By.ID, "zeroWidthButton")
overlapp_btn = (By.ID, "overlappedButton")
transparent_btn = (By.ID, "transparentButton")
invisible_btn = (By.ID, "invisibleButton")
notdisplayed_btn = (By.ID, "notdisplayedButton")
offscreen_btn = (By.ID, "offscreenButton")

btns = [remove_btn, zeroWidth_btn, overlapp_btn, transparent_btn, invisible_btn, notdisplayed_btn, offscreen_btn]

def make_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--start-maximized")
    return webdriver.Chrome(options=options)

def visibility():
    try:
        driver.get(BASE_URL)

        visibility_btn = driver.find_element(By.LINK_TEXT, "Visibility")
        visibility_btn.click()
        time.sleep(2)

        hide_button = driver.find_element(*hide_btn)
        hide_button.click()
        time.sleep(1)
        
        for item in btns:

            # change 2: find_elements (plural) so len() works for the removed button
            elements = driver.find_elements(*item)

            if item == remove_btn:
                assert len(elements) == 0, ValueError(f"Expected 0 elements for {item}")
                continue

            # for all other buttons we need a single element
            elements = elements[0]

            if item == zeroWidth_btn:
                assert "zerowidth" in elements.get_attribute("class"), ValueError(f"Expected 'zerowidth' not in class for {item}") 
            elif item == overlapp_btn:
                hiding_layer = driver.find_elements(By.ID, "hidingLayer")
                assert len(hiding_layer) > 0, ValueError(f"Expected 'hidingLayer' div to cover {item}")
            elif item == transparent_btn:
                assert "opacity: 0" in elements.get_attribute("style"), ValueError(f"Expected 'opacity: 0' not in style for {item}")
            elif item == invisible_btn:
                assert "visibility: hidden" in elements.get_attribute("style"), ValueError(f"Expected 'visibility: hidden' not in style for {item}")
            elif item == notdisplayed_btn:
                assert "display: none" in elements.get_attribute("style"), ValueError(f"Expected 'display: none' not in style for {item}")
            elif item == offscreen_btn:
                assert "offscreen" in elements.get_attribute("class"), ValueError(f"Expected 'offscreen' not in class for {item}")
            else:
                assert not elements.is_displayed()

        print("Visibility test passed!")
    except Exception as e:
        print(f"Visibility failed: {e}")
    finally:
        driver.quit()



def progress_bar():
    try:
        driver.get(BASE_URL)
        progressbar_btn =driver.find_element(By.LINK_TEXT, "Progress Bar")
        progressbar_btn.click()
        start_btn = driver.find_element(By.ID, "startButton")
        start_btn.click()
        time.sleep(2)
        stop_btn = driver.find_element(By.ID, "stopButton")
        stop_btn.click()
        result = driver.find_element(By.ID, "result").text
        print(result)
        
        # start_time = time.time()
        # stop_btn.click()
        # end_time = time.time()
        # duration = end_time - start_time
        # print(duration)
    except Exception as e:
        print(f"Progress Bar failed: {e}")
    finally:
        driver.quit()


def test_input():
    try:
        driver.get(BASE_URL)
        textinput_btn = driver.find_element(By.LINK_TEXT, "Text Input")
        textinput_btn.click()

        text = "Varduhi Armine"
        new_btn = driver.find_element(By.ID, "newButtonName")
        new_btn.send_keys(text)
        update_btn = driver.find_element(By.ID, "updatingButton")
        update_btn.click()

        assert text in update_btn.text
        driver.save_screenshot("screen.png")
        print("Text input test passed")
    except Exception as e:
        print(f"Text Input failed: {e}")
    finally:
        driver.quit()


if __name__ == "__main__":
    driver = make_driver()
    driver.maximize_window()
    time.sleep(2)
    visibility()
    progress_bar()
    test_input()