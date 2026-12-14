import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import logging

logging.basicConfig(
    filename="workshopVM.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8"
)

def visibility():
    visibility_btn = driver.find_element(By.LINK_TEXT, "Visibility")
    time.sleep(2)
    visibility_btn.click()

    hide_btn = driver.find_element(By.ID, "hideButton")
    remove_btn = driver.find_element(By.ID, "removedButton")
    zeroWidth_btn = driver.find_element(By.ID, "zeroWidthButton")
    overlapped_btn = driver.find_element(By.ID, "overlappedButton")
    transparent_btn = driver.find_element(By.ID, "transparentButton")
    invisible_btn = driver.find_element(By.ID, "invisibleButton")
    notdisplayed_btn = driver.find_element(By.ID, "notdisplayedButton")
    offscreen_btn = driver.find_element(By.ID, "offscreenButton")

    hide_btn.click()
    time.sleep(1)

    assert len(driver.find_elements(By.ID, "removedButton")) == 0, logging.error(f"{remove_btn} Removed button is still in the DOM")
    logging.info("Removed button is not in the DOM")

    assert zeroWidth_btn.size["width"] == 0, logging.error("Zero Width button is still visible")
    logging.info("Zero Width button is hidden")

    try:
        overlapped_btn.click()
        assert False, logging.error("Overlapped button was clicked, meaning it is not covered")
    except Exception:
        pass
    logging.info("Expected behavior: button is overlapped")

    assert transparent_btn.value_of_css_property("opacity") == "0", logging.error("Opacity is not 0")
    logging.info("Opacity button is hidden")

    assert not invisible_btn.is_displayed(), logging.error("Visibility Hidden button is displayed")
    assert not notdisplayed_btn.is_displayed(), logging.error("Display None button is displayed")
    logging.info("Visibility Hidden and Display None buttons are hidden")

    assert offscreen_btn.location["x"] < 0 or offscreen_btn.location["y"] < 0, logging.error("Offscreen button is still inside the viewport")
    logging.info("Offscreen button is hidden")
    logging.info("All 7 buttons verified successfully!")


def progress_bar():
    try:
        progress_link = driver.find_element(By.LINK_TEXT, "Progress Bar")
        progress_link.click()
        logging.info("Navigated to Progress Bar page")

        start_btn = driver.find_element(By.ID, "startButton")
        stop_btn = driver.find_element(By.ID, "stopButton")
        bar = driver.find_element(By.ID, "progressBar")

        start_btn.click()
        start_time = time.time()
        logging.info("Clicked Start button")

        while True:
            current_value = int(bar.get_attribute("aria-valuenow"))
            if current_value >= 75:
                stop_btn.click()
                break

        stop_btn.click()
        end_time = time.time()
        logging.info("Clicked Stop button")

        duration = end_time - start_time

        logging.info(f"Duration: {duration} seconds")
        time.sleep(2)

    except Exception as e:
        logging.error(f"Progress Bar failed: {e}")

    finally:
        time.sleep(2)
        driver.find_element(By.LINK_TEXT, "UITAP").click()
        logging.info("Returned to Home page")

def text_input():
    try:
        text_input_link = driver.find_element(By.LINK_TEXT, "Text Input")
        text_input_link.click()
        logging.info("Navigated to Text Input page")

        input_field = driver.find_element(By.ID, "newButtonName")
        updating_btn = driver.find_element(By.ID, "updatingButton")

        input_text = "Submit"
        input_field.send_keys(input_text)
        logging.info(f"Entered text: {input_text}")

        updating_btn.click()
        logging.info("Clicked Updating button")

        assert updating_btn.text == input_text, logging.error(f"Expected '{input_text}', but got '{updating_btn.text}'")
        logging.info(f"Button text updated successfully to: {updating_btn.text}")

    except Exception as e:
        logging.error(f"Text Input failed: {e}")

    finally:
        time.sleep(2)


if __name__ == "__main__":
    chrome_options = Options()
    chrome_options.add_argument("--ignore-certificate-errors")
    chrome_options.add_argument("--allow-running-insecure-content")
    chrome_options.add_argument("--disable-features=HttpsFirstBalancedModeAutoEnable,HttpsUpgrades")
    driver = webdriver.Chrome(options=chrome_options)

    driver.maximize_window()
    driver.set_page_load_timeout(15)

    driver.get("http://uitestingplayground.com")

    visibility()
    driver.get("http://uitestingplayground.com")  
    time.sleep(2)

    progress_bar()
    text_input()

    driver.quit()