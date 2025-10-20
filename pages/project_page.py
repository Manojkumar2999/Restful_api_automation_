from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class ProjectPage:
    def __init__(self, driver):
        self.driver = driver
        self.details_tab = (By.XPATH, "//*[contains(text(),'Details')]")
        self.videos_tab = (By.XPATH, "//*[contains(text(),'Videos')]")
        self.back_btn = (By.XPATH, "//*[contains(text(),'Back') or contains(text(),'All Titles')]")

    def go_to_details_tab(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.details_tab)).click()
        time.sleep(5)  # Required 5–10 sec wait as per assignment

    def go_to_videos_tab(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.videos_tab)).click()

    def go_back(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.back_btn)).click()
