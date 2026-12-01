from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pageObjects.base_page import BasePage

class BillPayPage(BasePage):
    bill_pay_link = (By.XPATH, "//*[@id='leftPanel']/ul/li[4]/a")
    payee_name = (By.XPATH, "//*[@id='billpayForm']/form/table/tbody/tr[1]/td[2]/input")
    street = (By.NAME, "payee.address.street")
    city = (By.NAME, "payee.address.city")
    state = (By.NAME, "payee.address.state")
    zipcode = (By.NAME, "payee.address.zipCode")
    phone = (By.NAME, "payee.phoneNumber")
    account = (By.NAME, "payee.accountNumber")
    verify_account = (By.XPATH, "//*[@id='billpayForm']/form/table/tbody/tr[9]/td[2]/input")
    amount = (By.XPATH, "//*[@id='billpayForm']/form/table/tbody/tr[11]/td[2]/input")
    send_payment_btn = (By.XPATH, "//*[@id='billpayForm']/form/table/tbody/tr[14]/td[2]/input")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def pay_bill(self, name, street, city, state, zipcode, phone, acc, verify, amt):
        self.click(self.bill_pay_link)
        self.enter_text(self.payee_name, name)
        self.enter_text(self.street, street)
        self.enter_text(self.city, city)
        self.enter_text(self.state, state)
        self.enter_text(self.zipcode, zipcode)
        self.enter_text(self.phone, phone)
        self.enter_text(self.account, acc)
        self.enter_text(self.verify_account, verify)
        self.enter_text(self.amount, amt)
        self.click(self.send_payment_btn)