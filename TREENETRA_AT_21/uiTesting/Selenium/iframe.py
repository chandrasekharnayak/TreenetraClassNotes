from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get('https://rahulshettyacademy.com/AutomationPractice/')
driver.implicitly_wait(5)


#driver switch to iframe
#iframe access by either id or name.

#switch
driver.switch_to.frame('courses-iframe')

course = driver.find_element(By.PARTIAL_LINK_TEXT,'Courses').click()


wait = WebDriverWait(driver,10)
data = wait.until(EC.presence_of_element_located((By.XPATH,"//h1[text()='Browse products']")))
print(data.text)

time.sleep(3)
#return main frame
driver.switch_to.default_content()

prac_data = driver.find_element(By.XPATH,"//h1[text()='Practice Page']").text
print(prac_data)



time.sleep(3)
driver.quit()