from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import logging

# Configure logging for this module
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

class VideoPlayerPage:
    """
    Page Object Model class for handling video player operations.
    
    This class provides methods to interact with video players on web pages,
    including playing, pausing, changing resolution settings, and volume control.
    """
    
    def __init__(self, driver):
        """
        Initialize the VideoPlayerPage with a WebDriver instance.
        
        Args:
            driver: Selenium WebDriver instance for browser automation
        """
        logger.info("Initializing VideoPlayerPage")
        self.driver = driver
        
        # Video player control element locators
        self.click_video_tag = (By.XPATH, '//*[@aria-label="Play Video"]')  # Initial video play button
        self.play_tag = (By.XPATH, '//*[@aria-label="Play"]')              # Play control button
        self.pause_tag = (By.XPATH, '//*[@aria-label="Pause"]')            # Pause control button
        self.video_tag = (By.XPATH, '//div[@class="jw-media jw-reset"]/video')  # Main video element
        self.iframe = (By.TAG_NAME, 'iframe')                              # Video iframe container
        self.Settings_tag = (By.XPATH, '//*[@aria-label="Settings"]')      # Settings menu button
        
        logger.info("VideoPlayerPage initialized successfully")




    def video_operation(self, play_time=10):
        """
        Perform comprehensive video operations including play, pause, volume control, and resolution changes.
        
        This method:
        1. Clicks the initial video play button
        2. Switches to video iframe
        3. Controls video playback (play/pause)
        4. Sets volume to 50%
        5. Tests different video resolutions (480p, 720p)
        6. Returns to default content frame
        
        Args:
            play_time (int): Duration in seconds to play the video initially (default: 10)
            
        Returns:
            bool: True if operation completed successfully, False otherwise
        """
        logger.info(f"Starting video operation with play_time: {play_time} seconds")
        
        try:
            # Step 1: Click the initial video play button
            logger.info("Waiting for video play button to be present")
            video = WebDriverWait(self.driver, 30).until(EC.presence_of_element_located(self.click_video_tag))
            logger.info("Video play button found, clicking it")
            video.click()
            
            # Step 2: Switch to video iframe
            logger.info("Waiting for video iframe to be present")
            iframe = WebDriverWait(self.driver, 30).until(EC.presence_of_element_located(self.iframe))
            logger.info("Iframe found, switching to iframe context")
            self.driver.switch_to.frame(iframe)

            # Step 3: Get video element and start playback operations
            logger.info("Waiting for video element to be present in iframe")
            video_play = WebDriverWait(self.driver, 50).until(EC.presence_of_element_located(self.video_tag))
            
            # Start video playback
            logger.info("Starting video playback")
            self.driver.execute_script("arguments[0].play();", video_play)
            
            # Play for specified duration
            logger.info(f"Playing video for {play_time} seconds")
            time.sleep(play_time)
            
            # Pause and resume video to test controls
            logger.info("Pausing video")
            self.driver.execute_script("arguments[0].pause();", video_play)
            
            logger.info("Resuming video playback")
            self.driver.execute_script("arguments[0].play();", video_play)
            
            # Step 4: Set volume to 50%
            logger.info("Setting video volume to 50%")
            self.driver.execute_script(f"document.querySelector('video').volume = '0.5';")
            
            # Step 5: Test different video resolutions
            logger.info("Testing video resolution changes")
            for res in [480, 720]:
                try:
                    logger.info(f"Attempting to change resolution to {res}p")
                    resol = self.driver.find_element(self.Settings_tag)  
                    resol.click()
                    logger.info(f"Settings menu opened, looking for {res}p option")
                    
                    option = self.driver.find_element(By.XPATH, f"//*[contains(text(),'{res}')]")
                    self.driver.execute_script("arguments[0].click();", option)
                    logger.info(f"Successfully changed resolution to {res}p")
                    time.sleep(2)  # Wait for resolution change to take effect
                    
                except Exception as e:
                    logger.warning(f"Resolution {res}p not found or not accessible: {str(e)}")
                    print(f"Resolution {res} not found.")
            
            # Step 6: Final pause and cleanup
            logger.info("Pausing video before cleanup")
            self.driver.execute_script("arguments[0].pause();", video_play)
            
            # Switch back to default content
            logger.info("Switching back to default content")
            self.driver.switch_to.default_content()
            
            logger.info("Video operation completed successfully")
            

        except Exception as e:
            # logger.error(f"Error during video operation: {str(e)}")
            print("Error -------", str(e))
            
            # Ensure we switch back to default content even on error
            try:
                self.driver.switch_to.default_content()
                logger.info("Switched back to default content after error")
            except:
                # logger.error("Failed to switch back to default content after error")
                print("Error -------", str(e))

            

