from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pageObjects.base_page import BasePage
import time

class TransactionsPage(BasePage):
    find_trans_link = (By.XPATH, "//*[@id='leftPanel']/ul/li[5]/a")
    transaction_date = (By.XPATH, "//*[@id='transactionDate']")
    find_by_date_btn = (By.XPATH, "//*[@id='findByDate']")
    first_transaction = (By.XPATH, "//*[@id='transactionBody']/tr/td[2]/a")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def find_by_date(self, date):
        self.click(self.find_trans_link)
        self.enter_text(self.transaction_date, date)
        self.click(self.find_by_date_btn)
        time.sleep(1)
        self.click(self.first_transaction)