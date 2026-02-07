import pytest

from data.urls import HOME_URL
from helpers.waits import wait_visible
from locators.locators import ConstructorPageLocators


class TestConstructor:

    @pytest.mark.parametrize(
        "tab_locator",
        [
            ConstructorPageLocators.BUNS_TAB,
            ConstructorPageLocators.SAUCES_TAB,
            ConstructorPageLocators.TOPPINGS_TAB,
        ],
    )
    def test_go_to_constructor_tabs(self, driver, tab_locator):
        driver.get(HOME_URL)

        wait_visible(driver, tab_locator).click()

        tab = wait_visible(driver, tab_locator)
        assert "current" in tab.get_attribute("class")
