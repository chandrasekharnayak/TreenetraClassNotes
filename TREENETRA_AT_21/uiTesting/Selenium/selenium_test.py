from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()

url = 'https://www.facebook.com/'

#navigate to the url
driver.get(url)

time.sleep(3)

'''username = driver.find_element(By.ID,'email')
username.send_keys('abcd123@gmail.com')

password = driver.find_element(By.NAME,"pass")
password.send_keys('qwerty')

login = driver.find_element(By.NAME,'login')
login.click()'''

#link text
# link = driver.find_element(By.LINK_TEXT,"Forgotten password?").click()

#Partila link text
# link = driver.find_element(By.PARTIAL_LINK_TEXT,'Forgotten').click()


a_tag = driver.find_elements(By.TAG_NAME,'a')
# print(a_tag)
for i in a_tag:
    print(i.text)
# print(len(a_tag))

time.sleep(5)
driver.quit()

