from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import TestLocators
from generator import generate_unique_email
from urls import (REGISTER_URL, LOGIN_URL)

class TestRegistration:
    
    def test_successful_registration(self, driver):
        driver.get(REGISTER_URL)
        email = generate_unique_email()
        driver.find_element(*TestLocators.REG_NAME_INPUT).send_keys("Иван")
        driver.find_element(*TestLocators.REG_EMAIL_INPUT).send_keys(email)
        driver.find_element(*TestLocators.REG_PASSWORD_INPUT).send_keys("password999")
        driver.find_element(*TestLocators.REG_REGISTER_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.url_to_be(LOGIN_URL))
        assert driver.current_url == LOGIN_URL

    def test_registration_password_error(self, driver):
        driver.get(REGISTER_URL)
        email = generate_unique_email()    
        driver.find_element(*TestLocators.REG_NAME_INPUT).send_keys("Иван")
        driver.find_element(*TestLocators.REG_EMAIL_INPUT).send_keys(email)
        driver.find_element(*TestLocators.REG_PASSWORD_INPUT).send_keys("999")
        driver.find_element(*TestLocators.REG_REGISTER_BUTTON).click()
        error_message = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(TestLocators.REG_PASSWORD_ERROR))
        assert error_message.is_displayed()

