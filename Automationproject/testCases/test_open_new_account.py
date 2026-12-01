import time
import pytest
from pageObjects.dashboard_page import DashboardPage
from pageObjects.login_page import LoginPage
from utilities.logger import LogGen
from pageObjects.open_new_account_page import OpenNewAccountPage
logger = LogGen.loggen()
@pytest.mark.order(4)
def test_open_new_acc(setUp):
    logger.info("===== START: test_open_new_acc =====")
    driver = setUp
    page = OpenNewAccountPage(driver)
    page.click_open_account_menu()
    time.sleep(1)
    page.select_account_type("SAVINGS")
    page.click_open_account()
    db = DashboardPage(driver)
    act_text = db.confirmation_text2()
    exp_text = "Congratulations, your account is now open."
    assert act_text == exp_text
    logger.info("New SAVINGS account opened")
    driver.save_screenshot("new_account.png")
    logger.info("===== END: test_open_new_acc - PASSED =====")
