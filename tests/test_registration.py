from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data.urls import REGISTER_URL
from locators.locators import RegistrationPageLocators
from utils.generators import generate_email, generate_password


class TestRegistration:

    def test_successful_registration(self, driver):
        driver.get(REGISTER_URL)

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(RegistrationPageLocators.NAME_INPUT)
        ).send_keys("Kristina")

        driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(generate_password())
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(),'Вход')]"))
        )

    def test_registration_with_short_password(self, driver):
        driver.get(REGISTER_URL)

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(RegistrationPageLocators.NAME_INPUT)
        ).send_keys("Kristina")

        driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys("123")
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

        error = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, "//p[contains(@class,'input__error')]"))
        )
        assert error.is_displayed()
