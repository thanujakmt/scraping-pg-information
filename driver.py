"""
This file initializes the Chrome driver.

"""


import undetected_chromedriver as uc
from selenium.webdriver.support.ui import WebDriverWait
from selenium import webdriver

def Driver(wait_time):

    """
    Initializes a Chrome WebDriver instance with specific options and a WebDriverWait object.

    Args:
    wait_time (int): The maximum amount of time (in seconds) to wait for elements to appear on the page.

    Returns:
    tuple: A tuple containing the WebDriver instance and the WebDriverWait object.
    """

    # Set up Chrome options
    options = webdriver.ChromeOptions()

    # Page load strategy set to 'eager' for faster load times
    options.page_load_strategy = 'eager'

    # Initialize the undetected Chrome WebDriver with specific version
    driver = uc.Chrome(use_subprocess = True,version_main = 134)

    # Create a WebDriverWait object to manage waiting for elements
    wait = WebDriverWait(driver,wait_time)
    return driver,wait
