import time
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import ElementClickInterceptedException

logging.basicConfig(
   level=logging.INFO,
   format="%(asctime)s | %(levelname)s | %(message)s",
   handlers=[
       logging.FileHandler("Workshop-MIM.log", mode="w", encoding="utf-8"),
       logging.StreamHandler()
   ]
)
logger = logging.getLogger(__name__)

URL = "http://uitestingplayground.com/"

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


def visibility_test(driver, locators):
   logger.info("===== Visibility test started =====")
   try:
       logger.info(f"Opening {URL}")
       driver.get(URL)
       time.sleep(2)
       logger.info("Clicking 'Visibility' link")
       driver.find_element(*locators["Visibility_link"]).click()
       time.sleep(2)
       logger.info("Clicking 'Hide' button")
       driver.find_element(*locators["Hide_button"]).click()
       time.sleep(2)

       assert len(driver.find_elements(*locators["Removed_button"])) == 0
       logger.info("Removed button is removed from DOM")

       assert "zerowidth" in driver.find_element(*locators["Zero_width_button"]).get_attribute("class")
       logger.info("Zero width button has zero width")

       try:
           driver.find_element(*locators["Overlapped_button"]).click()
           covered = False
       except ElementClickInterceptedException:
           covered = True
       assert covered
       logger.info("Overlapped button is covered by another element")

       assert "opacity: 0" in driver.find_element(*locators["Opacity_button"]).get_attribute("style")
       logger.info("Opacity 0 button is transparent")

       assert "visibility: hidden" in driver.find_element(*locators["Visibility_hidden_button"]).get_attribute("style")
       logger.info("Visibility hidden button is hidden")

       assert "display: none" in driver.find_element(*locators["Display_none_button"]).get_attribute("style")
       logger.info("Display none button is not displayed")

       assert "offscreen" in driver.find_element(*locators["Offscreen_button"]).get_attribute("class")
       logger.info("Offscreen button is moved offscreen")

       logger.info("Buttons are hidden")
       logger.info("Visibility test PASSED")
   except AssertionError as e:
       logger.error(f"Visibility test FAILED: {e}")


def progress_bar_test(driver, locators):
   try:
       logger.info(f"Opening {URL}")
       driver.get(URL)
       time.sleep(2)
       logger.info("Clicking 'Progress Bar' link")
       driver.find_element(*locators["Progress_link"]).click()
       time.sleep(2)
       logger.info("Clicking 'Start' button")
       driver.find_element(*locators["Start_button"]).click()
       time.sleep(5)
       logger.info("Clicking 'Stop' button")
       driver.find_element(*locators["Stop_button"]).click()
       time.sleep(1)

       result = driver.find_element(*locators["Result_label"]).text  # "Result: 12, duration: 5010"
       logger.info(f"Result label: {result}")
       duration = result.split("duration:")[1].strip()
       logger.info(f"Duration: {duration}")
       logger.info("Progress bar test PASSED")
   except Exception as e:
       logger.error(f"Progress bar test FAILED: {e}")


def test_input_text(driver, locators):
   try:
       logger.info(f"Opening {URL}")
       driver.get(URL)
       time.sleep(2)
       logger.info("Clicking 'Text Input' link")
       driver.find_element(*locators["Text_input_link"]).click()
       time.sleep(2)

       text = "Workshop_MIM"
       logger.info(f"Entering text: {text}")
       driver.find_element(*locators["Text_field"]).send_keys(text)
       logger.info("Clicking the button")
       driver.find_element(*locators["Updating_button"]).click()
       time.sleep(1)

       button_text = driver.find_element(*locators["Updating_button"]).text
       logger.info(f"Button text is: {button_text}")
       assert button_text == text, f"Expected '{text}', got '{button_text}'"
       logger.info("Text input test PASSED")
   except AssertionError as e:
       logger.error(f"Text input test FAILED: {e}")


if __name__ == "__main__":
   logger.info("Starting Chrome")
   driver = webdriver.Chrome()
   driver.maximize_window()
   try:
       visibility_test(driver, locators)
       progress_bar_test(driver, locators)
       test_input_text(driver, locators)
   finally:
       driver.quit()
       logger.info("Chrome closed")
