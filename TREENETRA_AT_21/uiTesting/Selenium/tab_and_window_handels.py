from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get('https://rahulshettyacademy.com/AutomationPractice/')
driver.maximize_window()
driver.implicitly_wait(5)

click_tab = driver.find_element(By.ID,'opentab').click()

tabs = driver.window_handles  # list of windows [past,current,future]

#switch
driver.switch_to.window(tabs[-1])
print(driver.title)

#back to main window
driver.switch_to.window(tabs[0])
print(driver.title)




time.sleep(3)
driver.quit()