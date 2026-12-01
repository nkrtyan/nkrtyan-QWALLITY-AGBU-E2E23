# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import Select
# import time

# driver = webdriver.Chrome()

# driver.get("https://www.letskodeit.com/practice")

# time.sleep(3)

# driver.find_element(By.LINK_TEXT, "Open Tab").click()

# # Switch to the second tab
# tabs = driver.window_handles
# driver.switch_to.window(tabs[1])

# category = Select(driver.find_element(By.NAME, "categories"))

# # for option in category.options: #category.options returns all the options inside that dropdown.
# #     print(option.text)

# category = Select(driver.find_element(By.NAME, "categories"))
# category.select_by_visible_text("Selenium WebDriver")

# driver.save_screenshot("screenshot.png")

# driver.quit()