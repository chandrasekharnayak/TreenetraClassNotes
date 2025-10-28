from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get('https://rahulshettyacademy.com/AutomationPractice/')
driver.implicitly_wait(5)


#alert
alert_click = driver.find_element(By.ID,'alertbtn').click()

time.sleep(3)
#switch to alert
alert = driver.switch_to.alert

#read the alert text.
print(alert.text)
alert.accept()


#pop-up
text_name = driver.find_element(By.ID,'name').send_keys('TREENETRA')
confirm_button = driver.find_element(By.ID,'confirmbtn').click()

#switch to pop-up
pop_up = driver.switch_to.alert

#read the text
print(pop_up.text)

pop_up.accept()

# pop_up.dismiss()

'''write something in pop up'''
# pop_up.send_keys()


driver.quit()


'''https://jqueryui.com
Droppable
Resizable
Selectable
Sortable



Button
Checkboxradio
Datepicker
Dialog
Menu
Progressbar
Selectmenu
Slider
Spinner
Tabs'''
