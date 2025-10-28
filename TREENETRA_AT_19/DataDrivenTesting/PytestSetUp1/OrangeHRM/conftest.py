from selenium import  webdriver
import pytest
import json

def load_test_data():
    with open(r"C:\Users\CHANDRASEKHAR\PycharmProjects\TREENETRAYoga\TREENETRACLASSNOTES\TREENETRA_AT_19\DataDrivenTesting\PytestSetUp1\OrangeHRM\data\login_page.json","r")as f:
        data = f.read()
        json_data = json.loads(data)
        return json_data


@pytest.fixture(scope='class')
def init_driver(request):
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
    request.cls.driver = driver
    yield
    print("\n[Teardown] Quitting browser...")
    driver.quit()