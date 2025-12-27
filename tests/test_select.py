from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

def test_select_dropdown_multiple_ways(driver):
    driver.get("https://the-internet.herokuapp.com/dropdown")

    select = Select(driver.find_element(By.ID, "dropdown"))

    select.select_by_visible_text("Option 1")
    assert select.first_selected_option.text == "Option 1"

    select.select_by_value("2")
    assert select.first_selected_option.text == "Option 2"

    select.select_by_index(1)
    assert select.first_selected_option.text == "Option 1"
