import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_valid_login(setup):
    setup.get("https://example-ecommerce.com/login")
    setup.find_element(By.ID, "username").send_keys("testuser")
    setup.find_element(By.ID, "password").send_keys("testpass")
    setup.find_element(By.ID, "loginBtn").click()
    time.sleep(2)
    assert "dashboard" in setup.current_url