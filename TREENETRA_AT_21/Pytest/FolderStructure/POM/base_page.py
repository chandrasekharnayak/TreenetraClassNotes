from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from TREENETRA_AT_19.SELENIUM.SeleniumWepages.WebTablke.table_web import driver


class BasePgae:
    def __init__(self,driver,timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(self.driver,timeout)

    def visit(self,url):
        self.driver.get(url)

    def find(self,locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_visiable(self,locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self,locator):
        el = self.find_visiable(locator)
        el.click()

    def type(self,locator,text):
        el = self.find_visiable(locator)
        el.clear()
        el.send_keys(text)

    def get_current_url(self):
        return driver.current_url

