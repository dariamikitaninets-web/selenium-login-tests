import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


LOGIN_URL = "https://the-internet.herokuapp.com/login"
OK_USER = "tomsmith"
OK_PASS = "SuperSecretPassword!"


@pytest.fixture
def driver():
    # Selenium Manager powinien sam dobrać driver (Selenium 4.6+)
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)  # niejawne oczekiwanie (ok jako baza)
    yield driver
    driver.quit()


def _login(driver, username: str, password: str):
    driver.get(LOGIN_URL)

    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "username").send_keys(username)

    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys(password)

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()


def test_successful_login(driver):
    _login(driver, OK_USER, OK_PASS)

    flash = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )
    text = flash.text

    assert "You logged into a secure area!" in text
    assert "/secure" in driver.current_url


def test_unsuccessful_login(driver):
    _login(driver, "wrong_user", "wrong_pass")

    flash = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )
    text = flash.text

    assert "Your username is invalid!" in text
    assert "/login" in driver.current_url
