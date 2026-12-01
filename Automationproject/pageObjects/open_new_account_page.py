from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pageObjects.base_page import BasePage
from selenium.webdriver.support.ui import Select

class OpenNewAccountPage(BasePage):
    open_account_link = (By.XPATH, "//*[@id='leftPanel']/ul/li[1]/a")
    account_type_dropdown = (By.ID, "type")
    open_account_button = (By.XPATH, "//*[@id='openAccountForm']/form/div/input")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def click_open_account_menu(self):
        self.click(self.open_account_link)

    def select_account_type(self, text):
        dropdown = self.driver.find_element(*self.account_type_dropdown)
        Select(dropdown).select_by_visible_text(text)

    def click_open_account(self):
        self.click(self.open_account_button)