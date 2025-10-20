from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TitlesPage:
    def __init__(self, driver):
        self.driver = driver

    def open_project(self, project_name):
        project_locator = (By.XPATH, f"//*[contains(text(), '{project_name}')]")
        WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(project_locator)
        ).click()
