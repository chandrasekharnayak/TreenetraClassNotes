from selenium import  webdriver
import time


driver = webdriver.Chrome()

#Naviate the url with browser

url = 'https://www.facebook.com/'
driver.get(url)

time.sleep(5)
driver.close()


