from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pageObjects.base_page import BasePage
class RegistrationPage(BasePage):
    first_name = (By.ID, 'customer.firstName')
    last_name = (By.ID, 'customer.lastName')
    Address = (By.ID, 'customer.address.street')
    city_name=(By.ID, 'customer.address.city')
    state_name=(By.ID, 'customer.address.state')
    zip_code=(By.ID, 'customer.address.zipCode')
    phone_number=(By.ID, 'customer.phoneNumber')
    ssn_number=(By.ID, 'customer.ssn')
    username=(By.ID, 'customer.username')
    password=(By.ID, 'customer.password')
    confirm_password=(By.ID, 'repeatedPassword')
    button=(By.XPATH, '//*[@id="customerForm"]/table/tbody/tr[13]/td[2]/input')


    def __init__(self, driver: WebDriver):
        super().__init__(driver)
    def register(self,fname,lname,address,cname,sname,zipcode,pnumber,ssn,username,password,confirm_password):
        self.enter_text(self.first_name,fname)
        self.enter_text(self.last_name,lname)
        self.enter_text(self.Address,address)
        self.enter_text(self.city_name,cname)
        self.enter_text(self.state_name,sname)
        self.enter_text(self.zip_code,zipcode)
        self.enter_text(self.phone_number,pnumber)
        self.enter_text(self.ssn_number,ssn)
        self.enter_text(self.username,username)
        self.enter_text(self.password,password)
        self.enter_text(self.confirm_password,confirm_password)
    def click_login(self):
        self.click(self.button)
