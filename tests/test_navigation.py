import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import TestLocators
from generator import generate_unique_email

class TestNavigation:

    @pytest.fixture
    def logged_in_driver(self, driver):
        email = generate_unique_email()
        password = "password999"
        
        driver.get(TestLocators.REGISTER_URL)
        driver.find_element(*TestLocators.REG_NAME_INPUT).send_keys("Иван")
        driver.find_element(*TestLocators.REG_EMAIL_INPUT).send_keys(email)
        driver.find_element(*TestLocators.REG_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*TestLocators.REG_REGISTER_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(TestLocators.LOGIN_URL))
        driver.find_element(*TestLocators.LOGIN_EMAIL_INPUT).send_keys(email)
        driver.find_element(*TestLocators.LOGIN_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*TestLocators.LOGIN_SUBMIT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(TestLocators.BASE_URL))
        return driver

    def test_go_to_personal_account(self, logged_in_driver):
        logged_in_driver.find_element(*TestLocators.HEADER_PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(logged_in_driver, 10).until(EC.url_contains("/account"))
        assert "/account" in logged_in_driver.current_url

    def test_go_from_account_to_constructor_via_button(self, logged_in_driver):
        logged_in_driver.find_element(*TestLocators.HEADER_PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(logged_in_driver, 10).until(EC.element_to_be_clickable(TestLocators.PROFILE_EXIT_BUTTON))
        logged_in_driver.find_element(*TestLocators.HEADER_CONSTRUCTOR_BUTTON).click()
        WebDriverWait(logged_in_driver, 10).until(EC.url_to_be(TestLocators.BASE_URL))
        assert logged_in_driver.current_url == TestLocators.BASE_URL

    def test_go_from_account_to_constructor_via_logo(self, logged_in_driver):
        logged_in_driver.find_element(*TestLocators.HEADER_PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(logged_in_driver, 10).until(EC.element_to_be_clickable(TestLocators.PROFILE_EXIT_BUTTON))
        logged_in_driver.find_element(*TestLocators.HEADER_LOGO).click()
        WebDriverWait(logged_in_driver, 10).until(EC.url_to_be(TestLocators.BASE_URL))
        assert logged_in_driver.current_url == TestLocators.BASE_URL

    def test_logout(self, logged_in_driver):
        logged_in_driver.find_element(*TestLocators.HEADER_PERSONAL_ACCOUNT_BUTTON).click()
        exit_button = WebDriverWait(logged_in_driver, 10).until(EC.element_to_be_clickable(TestLocators.PROFILE_EXIT_BUTTON))
        exit_button.click()
        WebDriverWait(logged_in_driver, 10).until(EC.url_to_be(TestLocators.LOGIN_URL))
        assert logged_in_driver.current_url == TestLocators.LOGIN_URL
