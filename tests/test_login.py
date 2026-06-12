from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import TestLocators
from urls import (BASE_URL, REGISTER_URL, FORGOT_PASSWORD_URL)

class TestLogin:

    def login(self, driver, registered_user):
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(TestLocators.LOGIN_EMAIL_INPUT))
        driver.find_element(*TestLocators.LOGIN_EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*TestLocators.LOGIN_PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*TestLocators.LOGIN_SUBMIT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(BASE_URL))
        return driver.current_url

    def test_login_from_main_page(self, driver, registered_user):
        driver.get(BASE_URL)
        driver.find_element(*TestLocators.MAIN_LOGIN_BUTTON).click()
        current_url = self.login(driver,registered_user)
        assert current_url == BASE_URL

    def test_login_from_personal_account_header(self, driver, registered_user):
        driver.get(BASE_URL)
        driver.find_element(*TestLocators.HEADER_PERSONAL_ACCOUNT_BUTTON).click()
        current_url = self.login(driver,registered_user)
        assert current_url == BASE_URL

    def test_login_from_registration_form(self, driver, registered_user):
        driver.get(REGISTER_URL)
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(TestLocators.REG_LOGIN_LINK)).click()
        current_url = self.login(driver,registered_user)
        assert current_url == BASE_URL

    def test_login_from_forgot_password_form(self, driver, registered_user):
        driver.get(FORGOT_PASSWORD_URL)
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(TestLocators.FORGOT_LOGIN_LINK)).click()
        current_url = self.login(driver,registered_user)
        assert current_url == BASE_URL

