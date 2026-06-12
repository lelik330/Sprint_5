from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import TestLocators
from urls import BASE_URL, LOGIN_URL

class TestNavigation:

    def test_go_to_personal_account(self, logged_in_driver):
        logged_in_driver.find_element(*TestLocators.HEADER_PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(logged_in_driver,10).until(EC.url_contains("/account"))
        assert "/account" in logged_in_driver.current_url

    def test_go_from_account_to_constructor_via_button(self, logged_in_driver):
        logged_in_driver.find_element(*TestLocators.HEADER_PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(logged_in_driver,10).until(EC.element_to_be_clickable(TestLocators.PROFILE_EXIT_BUTTON))
        logged_in_driver.find_element(*TestLocators.HEADER_CONSTRUCTOR_BUTTON).click()
        WebDriverWait(logged_in_driver,10).until(EC.url_to_be(BASE_URL))
        assert logged_in_driver.current_url == BASE_URL

    def test_go_from_account_to_constructor_via_logo(self, logged_in_driver):
        logged_in_driver.find_element(*TestLocators.HEADER_PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(logged_in_driver,10).until(EC.element_to_be_clickable(TestLocators.PROFILE_EXIT_BUTTON))
        logged_in_driver.find_element(*TestLocators.HEADER_LOGO).click()
        WebDriverWait(logged_in_driver,10).until(EC.url_to_be(BASE_URL))
        assert logged_in_driver.current_url == BASE_URL

    def test_logout(self, logged_in_driver):
        logged_in_driver.find_element(*TestLocators.HEADER_PERSONAL_ACCOUNT_BUTTON).click()
        exit_button = WebDriverWait(logged_in_driver,10).until(EC.element_to_be_clickable(TestLocators.PROFILE_EXIT_BUTTON))
        exit_button.click()
        WebDriverWait(logged_in_driver,10).until(EC.url_to_be(LOGIN_URL))
        assert logged_in_driver.current_url == LOGIN_URL

