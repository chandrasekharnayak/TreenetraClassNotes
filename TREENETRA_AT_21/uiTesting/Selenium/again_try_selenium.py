from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()

url = 'https://www.facebook.com/'

#navigate to the url
driver.get(url)

'''
id
name
class
tagname
link text 
partial text


'''

time.sleep(3)
#find_element() and find_elements()

#syntax

# driver.find_element(By.Loactername,'value')
'''username = driver.find_element(By.ID,'email').send_keys('qwertyui')
password = driver.find_element(By.NAME,'pass').send_keys('jvjhchg')
login_button = driver.find_element(By.NAME,'login').click()
'''

#link text and partial link text
'''only click hyperlink'''

# forgot_password_hyper_link = driver.find_element(By.LINK_TEXT,'Forgotten passwor?').click()

forgot_pass_with_pl = driver.find_element(By.PARTIAL_LINK_TEXT,'Forgotten').click()



time.sleep(3)
driver.quit()
