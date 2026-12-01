import time
import pytest
from pageObjects.dashboard_page import DashboardPage
from utilities.logger import LogGen
from pageObjects.bill_pay_page import BillPayPage
from pageObjects.login_page import LoginPage
logger = LogGen.loggen()
@pytest.mark.order(6)
def test_bill_pay(setUp):
    logger.info("===== START: test_bill_pay =====")
    driver = setUp
    page = BillPayPage(driver)
    page.pay_bill("asdf","123adsfd","sacjadf","karnataka","123456","1234567890","12345","12345","60")
    db = DashboardPage(driver)
    act_text = db.confirmation_text4()
    exp_text = "See Account Activity for more details."
    assert act_text == exp_text
    logger.info("Bill pay completed")
    driver.save_screenshot("bill_pay.png")
    logger.info("===== END: test_bill_pay - PASSED =====")