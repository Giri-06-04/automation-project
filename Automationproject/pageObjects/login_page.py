from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pageObjects.base_page import BasePage
class LoginPage(BasePage):
    username=(By.XPATH,"//*[@id='loginPanel']/form/div[1]/input")
    password=(By.XPATH,"//*[@id='loginPanel']/form/div[2]/input")
    login_button=(By.XPATH,"//*[@id='loginPanel']/form/div[3]/input")
    def __init__(self, driver: WebDriver):
        super().__init__(driver)
    def login(self,uname,passwd):
        self.enter_text(self.username,uname)
        self.enter_text(self.password,passwd)
    def click_login(self):
        self.click(self.login_button)
