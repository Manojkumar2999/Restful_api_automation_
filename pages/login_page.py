from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.pin_input = (By.CSS_SELECTOR, "input")
        self.submit_btn = (By.XPATH, "//button[contains(.,'Continue') or contains(.,'Enter')]")

    def open_url(self, url):
        self.driver.get(url)

    def enter_pin_and_login(self, pin):
        wait = WebDriverWait(self.driver, 15)
        wait.until(EC.presence_of_element_located(self.pin_input)).send_keys(pin)
        wait.until(EC.element_to_be_clickable(self.submit_btn)).click()
