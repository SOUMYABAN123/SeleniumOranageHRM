import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BaseURL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
Username= "Admin"
password = "admin123"''
@pytest.fixture(scope="class", autouse=True)
def Browser_Setup(request):
    chrome_options = Options()
    chrome_options.add_experimental_option("Detach", True)
    request.cls.driver = webdriver.Chrome(options=chrome_options)
    request.cls.driver.get(BaseURL)
    request.cls.driver.maximize_window()
    request.cls.driver.implicitly_wait(10)



