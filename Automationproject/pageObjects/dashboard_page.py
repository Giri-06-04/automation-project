from selenium.webdriver.common.by import By
from pageObjects.base_page import BasePage
class DashboardPage(BasePage):
    Login_confirmation= (By.XPATH,"//*[@id='showOverview']/h1")
    Registration_confirmation = (By.XPATH,"//*[@id='rightPanel']/p")
    Open_new_account_confirmation = (By.XPATH,"//*[@id='openAccountResult']/p[1]")
    transfer_fund_confirmation = (By.XPATH,"//*[@id='showResult']/p[2]")
    bill_fund_confirmation = (By.XPATH,"//*[@id='billpayResult']/p[2]")
    transaction_fund_confirmation= (By.XPATH,"//*[@id='rightPanel']/h1")
    update_contact_info_confirmation = (By.XPATH,"//*[@id='updateProfileResult']/h1")
    loan_request_confirmation= (By.XPATH,"//*[@id='loanStatus']")
    def __init__(self,driver):
        super().__init__(driver)
    def confirmation_text(self):
        text=self.get_text(self.Login_confirmation)
        return text
    def confirmation_text1(self):
        text1 = self.get_text(self.Registration_confirmation)
        return text1
    def confirmation_text2(self):
        text2 = self.get_text(self.Open_new_account_confirmation)
        return text2
    def confirmation_text3(self):
        text3 = self.get_text(self.transfer_fund_confirmation)
        return text3
    def confirmation_text4(self):
        text4 = self.get_text(self.bill_fund_confirmation)
        return text4
    def confirmation_text5(self):
        text5 = self.get_text(self.transaction_fund_confirmation)
        return text5
    def confirmation_text6(self):
        text6 = self.get_text(self.update_contact_info_confirmation)
        return text6
    def confirmation_text7(self):
        text7 = self.get_text(self.loan_request_confirmation)
        return text7
