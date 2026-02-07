from data.urls import HOME_URL
from data.credentials import TEST_EMAIL, TEST_PASSWORD
from helpers.auth import login
from locators.locators import MainPageLocators, ProfilePageLocators, ConstructorPageLocators


class TestProfile:

    def test_go_to_personal_account(self, driver):
        login(driver, TEST_EMAIL, TEST_PASSWORD)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

        assert driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).is_displayed()

    def test_go_to_constructor_by_button(self, driver):
        login(driver, TEST_EMAIL, TEST_PASSWORD)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*ProfilePageLocators.CONSTRUCTOR_LINK).click()

        assert driver.find_element(*ConstructorPageLocators.BUNS_TAB).is_displayed()

    def test_go_to_constructor_by_logo(self, driver):
        login(driver, TEST_EMAIL, TEST_PASSWORD)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*MainPageLocators.LOGO).click()

        assert driver.find_element(*ConstructorPageLocators.BUNS_TAB).is_displayed()

    def test_logout(self, driver):
        login(driver, TEST_EMAIL, TEST_PASSWORD)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).click()

        driver.get(HOME_URL)
        assert driver.find_element(*MainPageLocators.LOGIN_BUTTON_HEADER).is_displayed()
