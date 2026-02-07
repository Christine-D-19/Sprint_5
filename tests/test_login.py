from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data.urls import HOME_URL, REGISTER_URL, FORGOT_PASSWORD_URL
from data.credentials import TEST_EMAIL, TEST_PASSWORD
from helpers.auth import login
from locators.locators import MainPageLocators, RegistrationPageLocators, LoginPageLocators, ProfilePageLocators


class TestLogin:

    def test_login_from_main_page(self, driver):
        driver.get(HOME_URL)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_HEADER).click()

        login(driver, TEST_EMAIL, TEST_PASSWORD)

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(ProfilePageLocators.CONSTRUCTOR_LINK)
        )

    def test_login_from_personal_account(self, driver):
        driver.get(HOME_URL)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

        login(driver, TEST_EMAIL, TEST_PASSWORD)

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(ProfilePageLocators.CONSTRUCTOR_LINK)
        )

    def test_login_from_registration_form(self, driver):
        driver.get(REGISTER_URL)
        driver.find_element(*RegistrationPageLocators.LOGIN_LINK).click()

        login(driver, TEST_EMAIL, TEST_PASSWORD)

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(ProfilePageLocators.CONSTRUCTOR_LINK)
        )

    def test_login_from_forgot_password_form(self, driver):
        driver.get(FORGOT_PASSWORD_URL)
        driver.find_element(*LoginPageLocators.LOGIN_LINK).click()

        login(driver, TEST_EMAIL, TEST_PASSWORD)

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(ProfilePageLocators.CONSTRUCTOR_LINK)
        )
