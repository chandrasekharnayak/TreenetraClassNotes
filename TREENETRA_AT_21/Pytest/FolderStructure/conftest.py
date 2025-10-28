import pytest
from selenium import webdriver
import time

@pytest.fixture(scope="function")
def setup_teardown():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()





















