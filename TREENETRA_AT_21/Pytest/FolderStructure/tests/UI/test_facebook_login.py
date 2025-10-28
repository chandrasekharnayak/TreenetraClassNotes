import time

import pytest
from selenium.webdriver.common.by import By
import json
import os

def load_test_data():
    # json_path = os.path.join(os.path.dirname(__file__),"test_data","fb_login_data.json")
    json_path = r"D:\TREENETRACLASSNOTES\TREENETRA_AT_21\Pytest\FolderStructure\test_data\fb_login_data.json"
    with open(json_path,'r') as f:
        return json.load(f)

@pytest.mark.parametrize("data", load_test_data())
def test_facebook_login(setup_teardown,data):

    email = data["email"]
    password = data["password"]
    expected = data["expected"]

    driver = setup_teardown
    #--------------login---------------

    driver.find_element(By.NAME,"username").send_keys(email)
    driver.find_element(By.NAME,"password").send_keys(password)
    driver.find_element(By.XPATH,"//button[@type='submit']").click()

    time.sleep(5)

    if expected =="positive":
        print(driver.title)
    else:
        print("login failed")