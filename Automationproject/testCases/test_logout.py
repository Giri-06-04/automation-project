import time
import pytest
from utilities.logger import LogGen
from pageObjects.logout_page import LogoutPage
logger = LogGen.loggen()
@pytest.mark.order(2)
@pytest.mark.order(10)
def test_logout(setUp):
    logger.info("===== START: test_logout =====")
    driver = setUp
    page = LogoutPage(driver)
    page.logout()
    logger.info("Logged out")
    driver.save_screenshot("logout.png")
    logger.info("===== END: test_logout - PASSED =====")