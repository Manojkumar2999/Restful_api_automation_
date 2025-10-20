"""
main.py — FYC Automation Script using Selenium + Page Object Model + BDD-style flow
"""
from utils.driver_setup import get_driver
from pages.login_page import LoginPage
from pages.titles_page import TitlesPage
from pages.project_page import ProjectPage
from pages.video_player_page import VideoPlayerPage
import time
from utils.config_reader import load_config
from selenium.webdriver.common.by import By




def main():
    driver = get_driver()
    config = load_config()
    URL = config["url"]
    PIN = config["pin"]
    PROJECT = config["project_name"]
    try:
        # Step 1: Login
        login = LoginPage(driver)
        login.open_url(URL)
        login.enter_pin_and_login(PIN)

        # Step 2: Open Project
        titles = TitlesPage(driver)
        titles.open_project(PROJECT)

        # Step 3-4: Switch Tabs
        project = ProjectPage(driver)
        project.go_to_details_tab()
        project.go_to_videos_tab()

        # Step 5–8: Video Controls
        player = VideoPlayerPage(driver)
        player.video_operation()
        
        # Logout
        try:
            driver.back()
            logout_btn = driver.find_element(By.ID,"signOutSideBar")
            logout_btn.click()
        except:
            print("Logout button not found — fallback skipped.")

        print("All steps executed successfully.")


    finally:
        driver.quit()

if __name__ == "__main__":
    main()
