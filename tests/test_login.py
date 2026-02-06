from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.locators import (
    MainPageLocators,
    LoginPageLocators,
    RegistrationPageLocators,
    ProfilePageLocators
)

TEST_EMAIL = "kristina_bogoslovskaya_44_123@yandex.com"
TEST_PASSWORD = "123456"


def login(driver):
    driver.get("https://stellarburgers.education-services.ru/login")

    driver.find_element(
        *LoginPageLocators.EMAIL_INPUT
    ).send_keys(TEST_EMAIL)

    driver.find_element(
        *LoginPageLocators.PASSWORD_INPUT
    ).send_keys(TEST_PASSWORD)

    driver.find_element(
        *LoginPageLocators.LOGIN_BUTTON
    ).click()


def test_login_from_main_page(driver):
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(*MainPageLocators.LOGIN_BUTTON_HEADER).click()

    login(driver)

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            ProfilePageLocators.CONSTRUCTOR_LINK
        )
    )


def test_login_from_personal_account(driver):
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

    login(driver)

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            ProfilePageLocators.CONSTRUCTOR_LINK
        )
    )


def test_login_from_registration_form(driver):
    driver.get("https://stellarburgers.education-services.ru/register")
    driver.find_element(*RegistrationPageLocators.LOGIN_LINK).click()

    login(driver)

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            ProfilePageLocators.CONSTRUCTOR_LINK
        )
    )


def test_login_from_forgot_password_form(driver):
    driver.get("https://stellarburgers.education-services.ru/forgot-password")
    driver.find_element(*LoginPageLocators.LOGIN_LINK).click()

    login(driver)

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            ProfilePageLocators.CONSTRUCTOR_LINK
        )
    )
    