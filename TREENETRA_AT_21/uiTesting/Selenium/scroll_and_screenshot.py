from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()
driver.get('https://rahulshettyacademy.com/AutomationPractice/')
driver.maximize_window()
driver.implicitly_wait(5)

#scroll_down
driver.execute_script("window.scrollTo(0,document.body.scrollHeight);")
time.sleep(3)

#scroll_up
driver.execute_script("window.scrollBy(0,-1000);")
time.sleep(3)

#screenshot

# driver.save_screenshot() # png,jpg,jpeg
# driver.get_screenshot_as_png() #only png
# driver.get_screenshot_as_base64() #base 64 encoding and decording
# driver.get_screenshot_as_file() #png,jpeg,jpg

#save screenshot
driver.save_screenshot('screenshot1.jpeg')


driver.quit()