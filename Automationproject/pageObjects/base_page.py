from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click(self,locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def enter_text(self,locator,value):
        element=self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(value)

    def get_text(self,locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def is_displayed(self,locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()

    def get_current_url(self):
        return self.driver.current_url
    def get_title(self):
        return self.driver.title
    def wait_for_element(self,locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    def get_attribute(self,locator,attribute):
        return self.wait.until(EC.presence_of_element_located(locator)).get_attribute(attribute)
    def scroll_to_element(self,locator):
        element=self.wait.until(EC.presence_of_all_elements_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
