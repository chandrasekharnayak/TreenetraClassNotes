from selenium import  webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager #auto versioning
import time

base_ulr = 'https://jqueryui.com/'

def make_driver(headless=False):
    opt = Options()
    if headless:
        opt.add_argument("--headless")
    opt.add_argument("--no-sandbox")
    opt.add_argument("--disbale-dev-shm-usage")
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()),options=opt)

def into_demo_frame(driver):
    WebDriverWait(driver,10).until(
        EC.frame_to_be_available_and_switch_to_it((By.CSS_SELECTOR,"iframe.demo-frame"))
    )

def back_to_main(driver):
    driver.switch_to.default_content()

def dropable(driver):
    driver.get(f"{base_ulr}droppable/")
    into_demo_frame(driver)
    src = WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.ID,"draggable")))
    tgt = driver.find_element(By.ID,"droppable")
    ActionChains(driver).drag_and_drop(src,tgt).perform()
    print("sucessfully drop")
    # assert
    back_to_main(driver)

def resizeable(driver):
    driver.get(f"{base_ulr}resizable/")
    into_demo_frame(driver)
    handel = WebDriverWait(driver,10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR,".ui-resizable-se"))

    )

    ActionChains(driver).click_and_hold(handel).move_by_offset(50,30).release().perform()
    time.sleep(3)
    print('Resizeable sucessful!!')
    back_to_main(driver)


def selectable(driver):
    driver.get(f"{base_ulr}selectable/")
    into_demo_frame(driver)
    itmes = WebDriverWait(driver,10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR,"#selectable li"))
    )
    ActionChains(driver).click(itmes[0]).click(itmes[1]).click(itmes[2]).perform()
    print('seletable sucessfull')
    back_to_main(driver)



if __name__ == '__main__':
    driver = make_driver(headless=False)
    dropable(driver)
    resizeable(driver)
    selectable(driver)