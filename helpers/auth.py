from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.locators import LoginPageLocators
from data.urls import LOGIN_URL


def login(driver, email: str, password: str, timeout: int = 10):

    driver.get(LOGIN_URL)

    WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)
    ).send_keys(email)

    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
