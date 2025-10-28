from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

#chrome option without headless

def run_tests(headless=True):
    chrome_option = Options()

    if headless:
        chrome_option.add_argument("--headless")

    chrome_option.add_argument("--no-sandbox")
    chrome_option.add_argument("--disbale-dev-shm-usage")

    driver = webdriver.Chrome(options=chrome_option)
    driver.implicitly_wait(5)


    start_time = time.time()

    driver.get("https://www.flipkart.com/")
    # print(driver.title)

    # search_box = driver.find_element(By.NAME,"q")
    # search_box.send_keys("Iphone")
    # search_box.send_keys(Keys.ENTER)
    #
    # check_box_apple = driver.find_element(By.XPATH,"//div[text()='Apple']/preceding-sibling::div")
    # check_box_apple.click()

    end_time = time.time()

    driver.quit()

    return end_time-start_time



normal_time = run_tests(False)
print(f"Excution time Headless=True {normal_time} seconds")

headless_time = run_tests()
print(f"Excution time Headless=False {headless_time} seconds")


