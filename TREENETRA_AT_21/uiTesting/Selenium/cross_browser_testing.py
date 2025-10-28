from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
import time

def run_chrome():
    chrome_service = ChromeService(r"C:\chromedriver-win64\chromedriver-win64\chromedriver.exe")
    driver = webdriver.Chrome(service=chrome_service)

    driver.get("https://www.flipkart.com/")

    time.sleep(3)

    driver.quit()
    print("Successfully chrome excuted")


def run_edge():
    edge_service = EdgeService(r"C:\edgedriver_win64\msedgedriver.exe")
    driver = webdriver.Edge(service=edge_service)

    driver.get("https://www.flipkart.com/")

    time.sleep(3)

    driver.quit()
    print("Successfully edge excuted")


run_chrome()
run_edge()