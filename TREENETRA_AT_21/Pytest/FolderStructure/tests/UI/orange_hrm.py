import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

username = driver.find_element(By.XPATH,"//input[@placeholder='Username']").send_keys("Admin")
password = driver.find_element(By.NAME,"password").send_keys("admin123")
login = driver.find_element(By.XPATH,"//button[@type='submit']").click()

time.sleep(3)

driver.quit()