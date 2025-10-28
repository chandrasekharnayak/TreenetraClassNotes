from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()
driver.get('https://rahulshettyacademy.com/AutomationPractice/')
driver.maximize_window()
driver.implicitly_wait(5)

action = ActionChains(driver)

mouse_id = driver.find_element(By.ID,'mousehover')
time.sleep(3)
action.move_to_element(mouse_id).perform()
time.sleep(3)

click_top = driver.find_element(By.XPATH,"//a[text()='Top']").click()

time.sleep(4)
driver.quit()

