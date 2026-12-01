from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pageObjects.base_page import BasePage

class RequestLoanPage(BasePage):
    request_loan_link = (By.XPATH, "//*[@id='leftPanel']/ul/li[7]/a")
    amount = (By.XPATH, "//*[@id='amount']")
    down_payment = (By.XPATH, "//*[@id='downPayment']")
    apply_btn = (By.XPATH, "//*[@id='requestLoanForm']/form/table/tbody/tr[4]/td[2]/input")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def request_loan(self, amount, downpayment):
        self.click(self.request_loan_link)
        self.enter_text(self.amount, amount)
        self.enter_text(self.down_payment, downpayment)
        self.click(self.apply_btn)