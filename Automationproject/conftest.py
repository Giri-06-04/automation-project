import os
import pytest
from selenium import webdriver
from utilities.read_config import ReadConfig


@pytest.fixture(scope="session")
def setUp():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)
    driver = webdriver.Chrome(options=options)
    driver.get(ReadConfig.get_application_url())
    driver.maximize_window()
    driver.implicitly_wait(10)

    # This one patch makes all screenshots go to screenshots/ folder
    orig_save = driver.save_screenshot

    def new_save(path):
        if not os.path.dirname(path):
            path = os.path.join("screenshots", path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        return orig_save(path)

    driver.save_screenshot = new_save

    yield driver
    driver.quit()