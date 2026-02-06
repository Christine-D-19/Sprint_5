from locators.locators import ConstructorPageLocators


def test_go_to_buns(driver):
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(*ConstructorPageLocators.BUNS_TAB).click()

    tab = driver.find_element(*ConstructorPageLocators.BUNS_TAB)
    assert "current" in tab.get_attribute("class")


def test_go_to_sauces(driver):
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(*ConstructorPageLocators.SAUCES_TAB).click()

    tab = driver.find_element(*ConstructorPageLocators.SAUCES_TAB)
    assert "current" in tab.get_attribute("class")


def test_go_to_fillings(driver):
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(*ConstructorPageLocators.TOPPINGS_TAB).click()

    tab = driver.find_element(*ConstructorPageLocators.TOPPINGS_TAB)
    assert "current" in tab.get_attribute("class")
    