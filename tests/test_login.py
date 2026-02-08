from data.urls import HOME_URL, REGISTER_URL, FORGOT_PASSWORD_URL
from data.credentials import TEST_EMAIL, TEST_PASSWORD
from helpers.auth import login
from helpers.waits import wait_visible
from locators.locators import (
    MainPageLocators,
    RegistrationPageLocators,
    LoginPageLocators,
    ProfilePageLocators
)


class TestLogin:

    def test_login_from_main_page(self, driver):
        driver.get(HOME_URL)
        wait_visible(driver, MainPageLocators.LOGIN_BUTTON_HEADER).click()

        login(driver, TEST_EMAIL, TEST_PASSWORD)

        constructor_link = wait_visible(driver, ProfilePageLocators.CONSTRUCTOR_LINK)
        assert constructor_link.is_displayed()

    def test_login_from_personal_account(self, driver):
        driver.get(HOME_URL)
        wait_visible(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

        login(driver, TEST_EMAIL, TEST_PASSWORD)

        constructor_link = wait_visible(driver, ProfilePageLocators.CONSTRUCTOR_LINK)
        assert constructor_link.is_displayed()

    def test_login_from_registration_form(self, driver):
        driver.get(REGISTER_URL)
        wait_visible(driver, RegistrationPageLocators.LOGIN_LINK).click()

        login(driver, TEST_EMAIL, TEST_PASSWORD)

        constructor_link = wait_visible(driver, ProfilePageLocators.CONSTRUCTOR_LINK)
        assert constructor_link.is_displayed()

    def test_login_from_forgot_password_form(self, driver):
        driver.get(FORGOT_PASSWORD_URL)
        wait_visible(driver, LoginPageLocators.LOGIN_LINK).click()

        login(driver, TEST_EMAIL, TEST_PASSWORD)

        constructor_link = wait_visible(driver, ProfilePageLocators.CONSTRUCTOR_LINK)
        assert constructor_link.is_displayed()
