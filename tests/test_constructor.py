import pytest
from selenium.webdriver.support.ui import WebDriverWait
from locators import TestLocators

class TestConstructor:

    def test_switch_to_sauces(self, driver):
        driver.get(TestLocators.BASE_URL)
        tab_sauces = driver.find_element(*TestLocators.TAB_SAUCES)
        tab_sauces.click()
        WebDriverWait(driver, 5).until(lambda d: "tab_tab_type_current" in tab_sauces.get_attribute("class"))
        assert "tab_tab_type_current" in tab_sauces.get_attribute("class")

    def test_switch_to_fillings(self, driver):
        driver.get(TestLocators.BASE_URL)
        tab_fillings = driver.find_element(*TestLocators.TAB_FILLINGS)
        tab_fillings.click()
        WebDriverWait(driver, 5).until(lambda d: "tab_tab_type_current" in tab_fillings.get_attribute("class"))
        assert "tab_tab_type_current" in tab_fillings.get_attribute("class")

    def test_switch_to_buns(self, driver):
        driver.get(TestLocators.BASE_URL)
        driver.find_element(*TestLocators.TAB_SAUCES).click()
        tab_buns = driver.find_element(*TestLocators.TAB_BUNS)
        tab_buns.click() 
        WebDriverWait(driver, 5).until(lambda d: "tab_tab_type_current" in tab_buns.get_attribute("class"))
        assert "tab_tab_type_current" in tab_buns.get_attribute("class")
