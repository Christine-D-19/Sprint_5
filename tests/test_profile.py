from data.credentials import TEST_EMAIL, TEST_PASSWORD
from data.urls import HOME_URL
from helpers.auth import login
from helpers.waits import wait_visible
from locators.locators import (
    MainPageLocators,
    ProfilePageLocators,
    ConstructorPageLocators
)


class TestProfile:

    def test_go_to_personal_account(self, driver):
        login(driver, TEST_EMAIL, TEST_PASSWORD)

        wait_visible(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

        profile_item = wait_visible(driver, ProfilePageLocators.PROFILE_MENU_ITEM)
        assert profile_item.is_displayed()

    def test_go_to_constructor_by_button(self, driver):
        login(driver, TEST_EMAIL, TEST_PASSWORD)

        wait_visible(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        wait_visible(driver, ProfilePageLocators.CONSTRUCTOR_LINK).click()

        buns_tab = wait_visible(driver, ConstructorPageLocators.BUNS_TAB)
        assert buns_tab.is_displayed()

    def test_go_to_constructor_by_logo(self, driver):
        login(driver, TEST_EMAIL, TEST_PASSWORD)

        wait_visible(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        wait_visible(driver, MainPageLocators.LOGO).click()

        buns_tab = wait_visible(driver, ConstructorPageLocators.BUNS_TAB)
        assert buns_tab.is_displayed()

    def test_logout(self, driver):
        login(driver, TEST_EMAIL, TEST_PASSWORD)

        wait_visible(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        wait_visible(driver, ProfilePageLocators.LOGOUT_BUTTON).click()

        driver.get(HOME_URL)
        login_btn = wait_visible(driver, MainPageLocators.LOGIN_BUTTON_HEADER)
        assert login_btn.is_displayed()
