import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import TestLocators
from generator import generate_unique_email

class TestLogin:

    @pytest.fixture(autouse=True)
    def register_user(self, driver):
        self.email = generate_unique_email()
        self.password = "password999"
        driver.get(TestLocators.REGISTER_URL)
        driver.find_element(*TestLocators.REG_NAME_INPUT).send_keys("Иван")
        driver.find_element(*TestLocators.REG_EMAIL_INPUT).send_keys(self.email)
        driver.find_element(*TestLocators.REG_PASSWORD_INPUT).send_keys(self.password)
        driver.find_element(*TestLocators.REG_REGISTER_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(TestLocators.LOGIN_URL))

    def login_and_verify(self, driver):
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(TestLocators.LOGIN_EMAIL_INPUT))
        driver.find_element(*TestLocators.LOGIN_EMAIL_INPUT).send_keys(self.email)
        driver.find_element(*TestLocators.LOGIN_PASSWORD_INPUT).send_keys(self.password)
        driver.find_element(*TestLocators.LOGIN_SUBMIT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(TestLocators.BASE_URL))
        assert driver.current_url == TestLocators.BASE_URL

    def test_login_from_main_page(self, driver):
        driver.get(TestLocators.BASE_URL)
        driver.find_element(*TestLocators.MAIN_LOGIN_BUTTON).click()
        self.login_and_verify(driver)

    def test_login_from_personal_account_header(self, driver):
        driver.get(TestLocators.BASE_URL)
        driver.find_element(*TestLocators.HEADER_PERSONAL_ACCOUNT_BUTTON).click()
        self.login_and_verify(driver)

    def test_login_from_registration_form(self, driver):
        driver.get(TestLocators.REGISTER_URL)
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(TestLocators.REG_LOGIN_LINK)).click()
        self.login_and_verify(driver)

    def test_login_from_forgot_password_form(self, driver):
        driver.get(TestLocators.FORGOT_PASSWORD_URL)
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(TestLocators.FORGOT_LOGIN_LINK)).click()
        self.login_and_verify(driver)
