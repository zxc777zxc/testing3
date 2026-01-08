from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
import time

edge_options = Options()
edge_options.add_argument("--start-maximized")

service = Service("edgedriver_win64/msedgedriver.exe")

driver = webdriver.Edge(service=service, options=edge_options)

try:
    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.CSS_SELECTOR, "#user-name").send_keys("standard_user")
    driver.find_element(By.CSS_SELECTOR, "#password").send_keys("secret_sauce")
    driver.find_element(By.CSS_SELECTOR, "#login-button").click()

    assert "Swag Labs" in driver.title



    filter_dropdown = driver.find_element(
        By.XPATH, "//select[@class='product_sort_container']"
    )
    filter_dropdown.send_keys("Price (low to high)")

    products = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(products) > 0

    print("SEARCH TEST PASSED")

finally:
    time.sleep(2)
    driver.quit()
