from data.urls import LOGIN_URL
from helpers.waits import wait_visible
from locators.locators import LoginPageLocators


def login(driver, email: str, password: str):

    driver.get(LOGIN_URL)

    email_input = wait_visible(driver, LoginPageLocators.EMAIL_INPUT)
    email_input.clear()
    email_input.send_keys(email)

    password_input = wait_visible(driver, LoginPageLocators.PASSWORD_INPUT)
    password_input.clear()
    password_input.send_keys(password)

    wait_visible(driver, LoginPageLocators.LOGIN_BUTTON).click()
