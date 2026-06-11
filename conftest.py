import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from generator import generate_unique_email
from locators import TestLocators
from urls import BASE_URL, LOGIN_URL, REGISTER_URL

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)

    yield driver

    driver.quit()

@pytest.fixture
def registered_user(driver):
    email = generate_unique_email()
    password = "password999"
    driver.get(REGISTER_URL)
    driver.find_element(*TestLocators.REG_NAME_INPUT).send_keys("Иван")
    driver.find_element(*TestLocators.REG_EMAIL_INPUT).send_keys(email)
    driver.find_element(*TestLocators.REG_PASSWORD_INPUT).send_keys(password)
    driver.find_element(*TestLocators.REG_REGISTER_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.url_to_be(LOGIN_URL))
    return {
        "email": email,
        "password": password
    }


@pytest.fixture
def logged_in_driver(driver, registered_user):
    driver.find_element(*TestLocators.LOGIN_EMAIL_INPUT).send_keys(registered_user["email"])
    driver.find_element(*TestLocators.LOGIN_PASSWORD_INPUT).send_keys(registered_user["password"])
    driver.find_element(*TestLocators.LOGIN_SUBMIT_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.url_to_be(BASE_URL))

    return driver
