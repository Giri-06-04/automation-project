import time
import pytest
from pageObjects.dashboard_page import DashboardPage
from utilities.logger import LogGen
from pageObjects.transactions_page import TransactionsPage
from pageObjects.login_page import LoginPage
logger = LogGen.loggen()
@pytest.mark.order(7)
def test_fund_transactions(setUp):
    logger.info("===== START: test_fund_transactions =====")
    driver = setUp
    page = TransactionsPage(driver)
    page.find_by_date("11-04-2026")
    db = DashboardPage(driver)
    act_text = db.confirmation_text5()
    exp_text = "Transaction Details"
    assert act_text == exp_text
    logger.info("Fund transactions checked")
    driver.save_screenshot("fund_transactions.png")
    logger.info("===== END: test_fund_transactions - PASSED =====")