from hrm_helper.Helper_method import Selenium_Helper
from selenium.webdriver.common.by import By

class LoginPage(Selenium_Helper):
    email_webelement = (By.XPATH, "//input[@name='username']")
    password_webelement = (By.XPATH, "//input[@name='password']")
    login_button_webelement = (By.XPATH, "//button")
    def __init__(self, driver):
        super().__init__(driver)


    def login(self, username, password):

        self.webelement_enter(self.email_webelement, username)
        self.webelement_enter(self.password_webelement, password)
        self.webelement_click(self.login_button_webelement)


