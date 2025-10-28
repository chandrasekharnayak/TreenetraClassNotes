from selenium import  webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()

#Naviate the url with browser
url = 'https://www.facebook.com/'
driver.get(url)

'''username = driver.find_element(By.ID,"email").send_keys('7008379108')
pssword = driver.find_element(By.NAME,"pass").send_keys("Agastya@108**")

submit = driver.find_element(By.NAME,"login").click()'''

#tagname
'''hyperlink = driver.find_elements(By.TAG_NAME,"a")
print(len(hyperlink))

for i in hyperlink:
    print(i)'''

#link text:- its required full string, follow case sesitive , partiall data not allowed
time.sleep(3)
# driver.find_element(By.LINK_TEXT,"Forgotten password?").click()

#partial link text:- its required partial string, follow case sesitive , partiall data is allowed
driver.find_element(By.PARTIAL_LINK_TEXT,"Forgotten").click()




time.sleep(5)
driver.close()