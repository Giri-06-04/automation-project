import time
import pytest
from pageObjects.dashboard_page import DashboardPage
from utilities.logger import LogGen
from pageObjects.update_contact_page import UpdateContactPage
from pageObjects.login_page import LoginPage
logger = LogGen.loggen()
@pytest.mark.order(8)
def test_update_contact_info(setUp):
    logger.info("===== START: test_update_contact_info =====")
    driver = setUp
    page = UpdateContactPage(driver)
    page.update_contact("dhee","coding","rajajinagar","Bengaluru","Karnataka","560010","1234567890")
    db = DashboardPage(driver)
    act_text = db.confirmation_text6()
    exp_text = "Profile Updated"
    assert act_text == exp_text
    logger.info("Contact info updated")
    driver.save_screenshot("update_contact_info.png")
    logger.info("===== END: test_update_contact_info - PASSED =====")