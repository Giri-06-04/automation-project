import time
import pytest
from utilities.logger import LogGen
from pageObjects.dashboard_page import DashboardPage
from pageObjects.registration_page import RegistrationPage

logger = LogGen.loggen()
@pytest.mark.order(1)

def test_registration(setUp):
    logger.info("===== START: test_registration =====")
    driver = setUp
    rp = RegistrationPage(driver)
    time.sleep(2)
    rp.register("dheecodin","lab","shimoga","shimoga","karnataka",577204,9045789456,12354,"Dheecodinglab114","abcdefg","abcdefg")
    time.sleep(2)
    rp.click_login()
    db = DashboardPage(driver)
    act_text = db.confirmation_text1()
    exp_text = "Your account was created successfully. You are now logged in."
    assert act_text == exp_text
    logger.info("registration success")
    driver.save_screenshot("register.png")
    logger.info("===== END: test_registration - PASSED =====")
