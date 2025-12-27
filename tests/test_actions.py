from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_actions_hover(driver):
    driver.get("https://the-internet.herokuapp.com/hovers")

    first_avatar = driver.find_element(By.CSS_SELECTOR, ".figure")
    ActionChains(driver).move_to_element(first_avatar).perform()

    caption = driver.find_element(By.CSS_SELECTOR, ".figure:nth-child(3) .figcaption h5")
    assert "name:" in caption.text.lower()

def test_actions_context_click(driver):
    driver.get("https://the-internet.herokuapp.com/context_menu")

    box = driver.find_element(By.ID, "hot-spot")
    ActionChains(driver).context_click(box).perform()

    alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
    assert "context menu" in alert.text.lower()
    alert.accept()
