from selenium import webdriver
from selenium.webdriver.common.by import By



def lacator_count():
    driver = webdriver.Chrome()
    driver.maximize_window()
    
    driver.get("https://www.letskodeit.com/practice")
    benz = driver.find_elements(By.ID, "benzradio") 
    honda = driver.find_elements(By.ID, "hondacheck")
    opentab = driver.find_elements(By.XPATH, '//*[@id="opentab"]')
    orange = driver.find_elements(By.XPATH, "//select[@id='multiple-select-example']/option[@value='orange']")
    peach = driver.find_elements(By.XPATH, "//select[@id='multiple-select-example']/option[@value='peach']") #TODO օռ ով սարքել մի տողով
    show = driver.find_elements(By.ID, "show-textbox") 
    show_hide = driver.find_elements(By.NAME, "show-hide")
    enter_name = driver.find_elements(By.NAME, "enter-name") 
    mouse_hover = driver.find_elements(By.ID, "mousehover") 
    course_name = driver.find_elements(By.CLASS_NAME,"course-name")              


    count_list = [benz,honda,opentab,orange,peach,show,show_hide,enter_name,mouse_hover,course_name ]
    count = 0
    for i in count_list:
        count += len(i)
     
    print(count)

if __name__ == "__main__":
    lacator_count()
