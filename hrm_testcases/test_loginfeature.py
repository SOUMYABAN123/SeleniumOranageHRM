import pytest
from conftest import *
from hrm_pages.login_page import LoginPage


@pytest.mark.userfixture("Browser_Setup")
class test_loginfeature:
    def setup_class(self):
        self.driver.get(BaseURL)
        self.driver.maximize_window()
        self.login_page = LoginPage(self.driver)

    def test_valid(self):
        self.login_page.login(Username, password)
        assert self.driver.title == "OrangeHRM"
        print("Login successful with valid credentials")

    def test_teardown(self):
        self.driver.quit()
        print("Browser closed after tests")







