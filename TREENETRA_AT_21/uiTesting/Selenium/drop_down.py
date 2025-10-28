#drop-down
'''

Selective dropdown
Auto-sugesstive dropdown

'''

#Selective dropdown

from selenium import webdriver
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

url = 'https://rahulshettyacademy.com/AutomationPractice/'
#navigate to url
driver.get(url)
driver.maximize_window()

'''drop_down = Select(driver.find_element(By.ID,'dropdown-class-example'))'''

#select by value
'''drop_down.select_by_value('option2')'''

#select by index
'''drop_down.select_by_index(3)'''

#select by text
'''drop_down.select_by_visible_text('Option1')'''


#Auto-sugeestive dropdown

auto_dropdown = driver.find_element(By.ID,'autocomplete').send_keys('ind')

time.sleep(3)
all_options = driver.find_elements(By.XPATH,"//ul[@id='ui-id-1']/li/div")
# print(all_options)
# print(len(all_options))

for i in all_options:
    if i.text == 'India':
        i.click()

time.sleep(3)
driver.quit()


