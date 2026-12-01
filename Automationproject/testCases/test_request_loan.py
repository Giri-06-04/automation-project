import time
import pytest
from pageObjects.dashboard_page import DashboardPage
from utilities.logger import LogGen
from pageObjects.request_loan_page import RequestLoanPage
from pageObjects.login_page import LoginPage
logger = LogGen.loggen()
@pytest.mark.order(9)
def test_request_loan(setUp):
    logger.info("===== START: test_request_loan =====")
    driver = setUp
    page = RequestLoanPage(driver)
    page.request_loan("300","50")
    db = DashboardPage(driver)
    act_text = db.confirmation_text7()
    exp_text = "Approved"
    assert act_text == exp_text
    logger.info("Loan requested 6000")
    driver.save_screenshot("request_loan.png")
    logger.info("===== END: test_request_loan - PASSED =====")