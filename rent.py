from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


edge_options = Options()
edge_options.add_argument("--start-maximized")

service = Service("edgedriver_win64/msedgedriver.exe")
driver = webdriver.Edge(service=service, options=edge_options)

try:
    driver.get("https://blazedemo.com/")


    from_city = Select(driver.find_element(By.CSS_SELECTOR, "select[name='fromPort']"))
    from_city.select_by_visible_text("Boston")

    to_city = Select(driver.find_element(By.XPATH, "//select[@name='toPort']"))
    to_city.select_by_visible_text("London")


    driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()


    driver.find_element(By.XPATH, "//table[@class='table']/tbody/tr[1]/td/input").click()


    driver.find_element(By.CSS_SELECTOR, "#inputName").send_keys("John Doe")
    driver.find_element(By.XPATH, "//input[@id='address']").send_keys("123 Main St")
    driver.find_element(By.CSS_SELECTOR, "#city").send_keys("New York")
    driver.find_element(By.XPATH, "//input[@id='state']").send_keys("NY")
    driver.find_element(By.CSS_SELECTOR, "#zipCode").send_keys("10001")
    driver.find_element(By.XPATH, "//input[@id='creditCardNumber']").send_keys("4111111111111111")
    driver.find_element(By.CSS_SELECTOR, "#creditCardMonth").clear()
    driver.find_element(By.CSS_SELECTOR, "#creditCardMonth").send_keys("12")
    driver.find_element(By.XPATH, "//input[@id='creditCardYear']").clear()
    driver.find_element(By.XPATH, "//input[@id='creditCardYear']").send_keys("2025")
    driver.find_element(By.CSS_SELECTOR, "#nameOnCard").send_keys("John Doe")


    driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()


    wait = WebDriverWait(driver, 10)
    header = wait.until(EC.presence_of_element_located((By.XPATH, "//h1")))

    assert "Thank you for your purchase" in header.text, "Title checkpoint failed!"

    print("Flight booking test passed!")

finally:
    time.sleep(2)
    driver.quit()
