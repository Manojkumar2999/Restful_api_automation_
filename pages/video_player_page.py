from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class VideoPlayerPage:
    def __init__(self, driver):
        self.driver = driver
        self.video_tag = (By.TAG_NAME, "video")

    def play_and_pause(self, play_time=10):
        video = WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(self.video_tag))
        self.driver.execute_script("arguments[0].play();", video)
        time.sleep(play_time)
        self.driver.execute_script("arguments[0].pause();", video)

    def continue_watching(self):
        try:
            cont_btn = self.driver.find_element(By.XPATH, "//*[contains(text(),'Continue Watching')]")
            self.driver.execute_script("arguments[0].click();", cont_btn)
            time.sleep(3)
        except:
            # fallback to JS play
            video = self.driver.find_element(*self.video_tag)
            self.driver.execute_script("arguments[0].play();", video)
            time.sleep(3)

    def set_volume(self, volume=0.5):
        self.driver.execute_script(f"document.querySelector('video').volume = {volume};")

    def change_resolution(self, res1='480p', res2='720p'):
        for res in [res1, res2]:
            try:
                option = self.driver.find_element(By.XPATH, f"//*[contains(text(),'{res}')]")
                self.driver.execute_script("arguments[0].click();", option)
                time.sleep(2)
            except:
                print(f"Resolution {res} not found.")

    def pause_video(self):
        self.driver.execute_script("document.querySelector('video').pause();")
