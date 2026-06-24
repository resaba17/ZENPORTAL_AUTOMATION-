from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class DashboardPage(BasePage):
    LOGOUT_BUTTON = (By.ID, "logout")

    def click_logout(self):
        self.click(self.LOGOUT_BUTTON)