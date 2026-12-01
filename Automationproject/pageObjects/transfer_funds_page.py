import time
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pageObjects.base_page import BasePage

class TransferFundsPage(BasePage):
    transfer_funds_link = (By.XPATH, "//*[@id='leftPanel']/ul/li[3]/a")
    amount_field = (By.XPATH, "//*[@id='amount']")
    transfer_button = (By.XPATH, "//*[@id='transferForm']/div[2]/input")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def transfer(self, amount):
        self.click(self.transfer_funds_link)
        self.enter_text(self.amount_field, amount)
        time.sleep(2)
        self.click(self.transfer_button)