from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self,driver):
        self.driver = driver
        self.username_input = (By.NAME,"username")
        self.password_input = (By.NAME,"password")
        self.login_button = (By.XPATH,"//button[@type='submit']")
        self.error = (By.XPATH,"//p[text()='Invalid credentials']")
        self.field_required = (By.XPATH,"//span[text()='Required']")
        self.forgot_password = (By.PARTIAL_LINK_TEXT,"Forgot your password?")


    def login(self,username,password):
        self.driver.find_element(*self.username_input).clear()
        self.driver.find_element(*self.username_input).send_keys(username)
        self.driver.find_element(*self.password_input).clear()
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.login_button).click()

    def click_forgot_password(self):
        self.driver.find_element(*self.forgot_password).click()


    def get_invalid_message(self):
        try:
            return self.driver.find_element(*self.error).text
        except:
            return None

    def user_field_required(self):
        try:
            return self.driver.find_element(*self.field_required).text
        except:
            return None

