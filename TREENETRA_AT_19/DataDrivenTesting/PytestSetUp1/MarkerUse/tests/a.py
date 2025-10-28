from selenium import  webdriver
from selenium.webdriver.common.by import By
import time
import os
import sys
import json

driver = webdriver.Chrome()
driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
# driver.maximize_window()
time.sleep(3)
#
# username = driver.find_element(By.XPATH,"//input[@name='username']")
# password = driver.find_element(By.XPATH,"//input[@name='password']")
# login = driver.find_element(By.XPATH,"//button[@type='submit']")
#
# username.send_keys('')
# password.send_keys('admin123')
# login.click()
#
# time.sleep(5)
# var = driver.find_element(By.XPATH,"//span[text()='Required']")

driver.f\\\


driver.quit()

# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'pages')))
# from login_page import LoginPage


# with open(r"C:\Users\CHANDRASEKHAR\PycharmProjects\TREENETRAYoga\TREENETRACLASSNOTES\TREENETRA_AT_19\DataDrivenTesting\PytestSetUp1\OrangeHRM\data\login_page.json")as f:
#     json_data = json.load(f)
#     print(json_data)