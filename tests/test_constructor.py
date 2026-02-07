import pytest

from data.urls import HOME_URL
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
        driver.find_element(*tab_locator).click()

        tab = driver.find_element(*tab_locator)
        assert "current" in tab.get_attribute("class")
