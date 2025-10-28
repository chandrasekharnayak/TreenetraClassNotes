from selenium import  webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()

url = 'https://opensource-demo.orangehrmlive.com/web/index.php/auth/login'

#navigate the url
driver.get(url)

time.sleep(3)

username_field = driver.find_element(By.NAME,'username').send_keys('Admin')
password_field = driver.find_element(By.NAME,"password").send_keys("admin123")
login_buttpn = driver.find_element(By.XPATH,"//div/button").click()

#find_element :- its return a string(like a single data), if data is not avilable it will return NoSuchElementException.
time.sleep(3)

#current title
title = driver.title
print('current web page title :-',title)

current_url = driver.current_url

if '/dashboard' in current_url:
    print('Login completed ')


#tagname :- count the perticular tags , how many time is in present, and also we can fetch the data inside that the tag
#find_elements :- its return a list of data, if data not found it will return a empty list
'''a_tag_count = driver.find_elements(By.TAG_NAME,'a')
print(a_tag_count)
print(len(a_tag_count))'''

# tab_section_count
tab_section_count = driver.find_elements(By.XPATH,'//li/a')
# print(tab_section_count)
# print(len(tab_section_count))

for each_link in tab_section_count:
    print(each_link.text)

driver.close()

