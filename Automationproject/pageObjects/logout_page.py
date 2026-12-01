from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pageObjects.base_page import BasePage

class LogoutPage(BasePage):
    logout_link = (By.XPATH, "//*[@id='leftPanel']/ul/li[8]/a")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def logout(self):
        self.click(self.logout_link)