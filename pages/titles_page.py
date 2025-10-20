from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TitlesPage:
    def __init__(self, driver):
        self.driver = driver

    def open_project(self, project_name):
        all_tittles_locator = (By.ID,"brd-01fvc8gs4sa9kjs8wxs6gnsn76")
        project_locator = (By.XPATH, f"//*[contains(text(), '{project_name}')]")
        WebDriverWait(self.driver, 50).until(
            EC.element_to_be_clickable(all_tittles_locator)
        ).click()
        WebDriverWait(self.driver, 50).until(
            EC.element_to_be_clickable(project_locator)
        ).click()
