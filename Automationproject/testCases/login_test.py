import time
import pytest
import openpyxl
from utilities.logger import LogGen
from pageObjects.dashboard_page import DashboardPage
from pageObjects.login_page import LoginPage

logger = LogGen.loggen()


def get_data():
    wb = openpyxl.load_workbook("testData/testdata.xlsx")
    sheet = wb.active
    return sheet.cell(1, 1).value, sheet.cell(1, 2).value


@pytest.mark.order(3)
def test_login(setUp):
    driver = setUp
    username, password = get_data()

    logger.info(f"Testing with {username}")
    lp = LoginPage(driver)
    time.sleep(3)
    lp.login(username, password)
    time.sleep(3)
    lp.click_login()
    time.sleep(3)

    db = DashboardPage(driver)
    assert db.confirmation_text() == "Accounts Overview"
    driver.save_screenshot("screenshots/login_page.png")