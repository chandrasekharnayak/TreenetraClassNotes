'''
OS ---- server--- application ---- DOM--- elements

server--- 100
80--elements --5 sec
20-- 15 20 10 25

impilict wait:- global wait
explict wait- conditional wait
fulent wait
'''

from selenium import  webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


driver = webdriver.Chrome()
driver.implicitly_wait(3)



url = 'https://rahulshettyacademy.com/seleniumPractise/#/'

driver.get(url)


serach_box = driver.find_element(By.CSS_SELECTOR,"input[type='search']").send_keys('ber')


buttons = driver.find_elements(By.XPATH,"//div[@class='product']//button")

for i in buttons:
    i.click()

cart_img_click = driver.find_element(By.XPATH,'//img[@alt="Cart"]').click()
procced_to_checkout = driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()

promo_text = driver.find_element(By.XPATH,"//input[@placeholder='Enter promo code']").send_keys('qwert')

apply_click = driver.find_element(By.XPATH,"//button[text()='Apply']").click()


wait = WebDriverWait(driver,10)

invalid = wait.until(EC.visibility_of_element_located((By.XPATH,"//span[contains(text(),'Invalid code ..!')]")))

assert 'ok' in invalid.text

# invlid= driver.find_element(By.XPATH,"//span[contains(text(),'Invalid code ..!')]")
# print(invlid.text)


time.sleep(3)
driver.quit()