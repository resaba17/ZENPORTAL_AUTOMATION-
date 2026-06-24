from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver 
    def click(self, locator):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator)).click()

    def enter_text(self,locator,text):
       print("Locator", locator)
       element = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
       element.clear()
       element.send_keys(text)
    def is_displayed(self,locator):
        return self.driver.find_element(*locator).is_displayed()
    def is_enabled(self,locator):
        return self.driver.find_element(*locator).is_enabled()
