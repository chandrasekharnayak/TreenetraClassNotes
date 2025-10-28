from selenium.webdriver.common.by import By
from .base_page import BasePgae

class LoginPage(BasePgae):

    URL = 'https://www.facebook.com/'

    EMAIL_INPUT = (By.ID,"email")
    PASSWORD_INPUT = (By.ID,"pass")
    LOGIN_BIN = (By.NAME,"login")

    LOGIN_ERROR = (By.CSS_SELECTOR,"._9ay7")

    def load(self):
        self.visit(self.URL)

    def login(self,username,password):
        self.type(self.EMAIL_INPUT,username)
        self.type(self.PASSWORD_INPUT,password)
        self.click(self.LOGIN_BIN)

    def is_login_error_displayed(self):
        try:
            self.find(self.LOGIN_ERROR)
            return True
        except:
            return False