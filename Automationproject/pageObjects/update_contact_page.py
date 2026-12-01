from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pageObjects.base_page import BasePage

class UpdateContactPage(BasePage):
    update_contact_link = (By.XPATH, "//*[@id='leftPanel']/ul/li[6]/a")
    first_name = (By.XPATH, "//*[@id='customer.firstName']")
    last_name = (By.XPATH, "//*[@id='customer.lastName']")
    street = (By.XPATH, "//*[@id='customer.address.street']")
    city = (By.XPATH, "//*[@id='customer.address.city']")
    state = (By.XPATH, "//*[@id='customer.address.state']")
    zipcode = (By.XPATH, "//*[@id='customer.address.zipCode']")
    phone = (By.XPATH, "//*[@id='customer.phoneNumber']")
    update_btn = (By.XPATH, "//*[@id='updateProfileForm']/form/table/tbody/tr[8]/td[2]/input")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def update_contact(self, fname, lname, street, city, state, zipcode, phone):
        self.click(self.update_contact_link)
        self.driver.find_element(*self.first_name).clear()
        self.enter_text(self.first_name, fname)
        self.driver.find_element(*self.last_name).clear()
        self.enter_text(self.last_name, lname)
        self.driver.find_element(*self.street).clear()
        self.enter_text(self.street, street)
        self.driver.find_element(*self.city).clear()
        self.enter_text(self.city, city)
        self.driver.find_element(*self.state).clear()
        self.enter_text(self.state, state)
        self.driver.find_element(*self.zipcode).clear()
        self.enter_text(self.zipcode, zipcode)
        self.driver.find_element(*self.phone).clear()
        self.enter_text(self.phone, phone)
        self.click(self.update_btn)