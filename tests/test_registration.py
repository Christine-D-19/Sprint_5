from data.urls import REGISTER_URL
from helpers.waits import wait_visible
from locators.locators import RegistrationPageLocators, LoginPageLocators
from utils.generators import generate_email, generate_password


class TestRegistration:

    def test_successful_registration(self, driver):
        driver.get(REGISTER_URL)

        name_input = wait_visible(driver, RegistrationPageLocators.NAME_INPUT)
        name_input.send_keys("Kristina")

        email_input = wait_visible(driver, RegistrationPageLocators.EMAIL_INPUT)
        email_input.send_keys(generate_email())

        password_input = wait_visible(driver, RegistrationPageLocators.PASSWORD_INPUT)
        password_input.send_keys(generate_password())

        wait_visible(driver, RegistrationPageLocators.REGISTER_BUTTON).click()

        title = wait_visible(driver, LoginPageLocators.TITLE)
        assert title.is_displayed()

    def test_registration_with_short_password(self, driver):
        driver.get(REGISTER_URL)

        wait_visible(driver, RegistrationPageLocators.NAME_INPUT).send_keys("Kristina")
        wait_visible(driver, RegistrationPageLocators.EMAIL_INPUT).send_keys(generate_email())
        wait_visible(driver, RegistrationPageLocators.PASSWORD_INPUT).send_keys("123")
        wait_visible(driver, RegistrationPageLocators.REGISTER_BUTTON).click()

        error = wait_visible(driver, RegistrationPageLocators.INPUT_ERROR)
        assert error.is_displayed()
