import time
import pytest
from pageObjects.dashboard_page import DashboardPage
from utilities.logger import LogGen
from pageObjects.transfer_funds_page import TransferFundsPage
from pageObjects.login_page import LoginPage

logger = LogGen.loggen()
@pytest.mark.order(5)
def test_transfer_funds(setUp):
    logger.info("===== START: test_transfer_funds =====")
    driver = setUp
    page = TransferFundsPage(driver)
    page.transfer("60")
    db = DashboardPage(driver)
    act_text = db.confirmation_text3()
    exp_text = "See Account Activity for more details."
    assert act_text == exp_text
    logger.info("Funds transferred 60")
    driver.save_screenshot("transfer_fund.png")
    logger.info("===== END: test_transfer_funds - PASSED =====")