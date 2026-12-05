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
visibility_btn = (By.LINK_TEXT, "Visibility")
hiding_layer_btn = (By.ID, "hidingLayer")
progressbar_btn = (By.LINK_TEXT, "Progress Bar")
start_btn = (By.ID, "startButton")
stop_btn = (By.ID, "stopButton")
result_btn = (By.ID, "result")
textinput_btn = (By.LINK_TEXT, "Text Input")
new_btn = (By.ID, "newButtonName")
update_btn = (By.ID, "updatingButton")

btns = [remove_btn, zeroWidth_btn, overlapp_btn, transparent_btn, invisible_btn, notdisplayed_btn, offscreen_btn]

def make_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--start-maximized")
    return webdriver.Chrome(options=options)

def visibility():
    driver = make_driver()
    try:
        driver.get(BASE_URL)

        visibility_button = driver.find_element(*visibility_btn)
        visibility_button.click()
        time.sleep(2)

        hide_button = driver.find_element(*hide_btn)
        hide_button.click()
        time.sleep(1)
        
        for item in btns:

            elements_list = driver.find_elements(*item)

            if item == remove_btn:
                assert len(elements_list) == 0, ValueError(f"Expected 0 elements for {item}")
                continue

            elements = elements_list[0]

            if item == zeroWidth_btn:
                assert "zerowidth" in elements.get_attribute("class"), ValueError(f"Expected 'zerowidth' not in class for {item}") 
            elif item == overlapp_btn:
                hiding_layer = driver.find_elements(*hiding_layer_btn)
                assert len(hiding_layer) > 0, ValueError(f"Expected 'hidingLayer' div don't cover {item}")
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
        driver.close()



def progress_bar():
    driver = make_driver()
    try:
        driver.get(BASE_URL)
        progressbar_button = driver.find_element(*progressbar_btn)
        progressbar_button.click()
        start_button = driver.find_element(*start_btn)
        start_button.click()
        time.sleep(2)
        stop_button = driver.find_element(*stop_btn)
        stop_button.click()
        result_button = driver.find_element(*result_btn)
        print(result_button.text)
        duration = result_button.text.split("duration:")[1].strip()
        print(f"duration: {duration}")
    except Exception as e:
        print(f"Progress Bar failed: {e}")
    finally:
        driver.close()


def test_input():
    driver = make_driver()
    try:
        driver.get(BASE_URL)
        textinput_button = driver.find_element(*textinput_btn)
        textinput_button.click()

        text = "Varduhi Armine"
        new_button = driver.find_element(*new_btn)
        new_button.send_keys(text)
        update_button = driver.find_element(*update_btn)
        update_button.click()

        assert text in update_button.text, ValueError("Expected text not found")
        driver.save_screenshot("screen.png")
        print("Text input test passed")
    except Exception as e:
        print(f"Text Input failed: {e}")
    finally:
        driver.close()


if __name__ == "__main__":
    visibility()
    progress_bar()
    test_input()
