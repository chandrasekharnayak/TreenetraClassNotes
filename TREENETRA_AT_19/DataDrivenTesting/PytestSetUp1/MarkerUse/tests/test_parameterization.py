import pytest
from selenium import  webdriver
from selenium.webdriver.common.by import By
import time

#pre-condition and post-condition

@pytest.fixture(scope='function')
def browser():
    #setup
    driver = webdriver.Chrome()
    driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
    driver.maximize_window()
    yield driver
    #teardown
    driver.quit()

#locater
username_locator = "//input[@name='username']"
password_locator = "//input[@name='password']"
login_locator = "//button[@type='submit']"


@pytest.mark.parametrize("username,password,expected_result",[
    ('Admin','admin123','dashboard'), #Positive test
    ('wrong username','admin123','Invalid'), #Negetive test username wrong
    ('Admin','wrong pass','Invalid'), #Negetive test pass wrong
    ('','admin123','Required'), # Negetive testing username empty
    ('Admin','','Required'), #Negetive testing password empty
    ('','','Required'), #Negetive testing both username and password empty

])
def test_login_parameterization_orangehrm(browser,username,password,expected_result):
    browser.implicitly_wait(5)

    username_input = browser.find_element(By.XPATH,username_locator)
    password_input = browser.find_element(By.XPATH,password_locator)
    login_button = browser.find_element(By.XPATH,login_locator)

    username_input.clear()
    password_input.clear()

    username_input.send_keys(username)
    password_input.send_keys(password)
    login_button.click()
    time.sleep(5)

    if expected_result =='dashboard':
        assert "/dashboard" in browser.current_url
    elif expected_result == 'Invalid':
        error = browser.find_element(By.XPATH,"//p[text()='Invalid credentials']")
        assert "Invalid credentials" in error.text
    elif expected_result == 'Required':
        error = browser.find_element(By.XPATH,"//span[text()='Required']")
        assert "Required" in error.text
