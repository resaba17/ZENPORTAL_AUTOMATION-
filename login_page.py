from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    USERNAME = (By.XPATH, "//input[@placeholder='Enter your mail']")
    PASSWORD = (By.XPATH, "//input[@type='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")

    def enter_username(self, username):
        self.enter_text(self.USERNAME, username)
    def enter_password(self, password):
        print("Trying to enter password...")
        self.enter_text(self.PASSWORD, password)
        print("Password entered")
    def click_login(self):
        self.click(self.LOGIN_BUTTON) 