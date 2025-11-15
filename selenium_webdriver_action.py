
"""
This file contains all the selenium actions

"""


from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from driver import Driver
from niche_details import WAIT_TIME
import random

# Initialize the Selenium WebDriver and wait object with a specified timeout
global driver
global wait
driver,wait = Driver(WAIT_TIME)
def open_website(url):
    """
    Opens the specified URL in the web browser.

    Args:
    url (str): The URL to open.
    """

    driver.get(url)

def close_driver():
    """
    Closes the web browser.
    """

    driver.close()

def quite_driver():
    """
    Closes the web browser.
    """

    driver.quit()
    
def do_vertical_scroll(querySelection):
    """
    Performs a vertical scroll on the web page.

    Args:
    querySelection (str): The query selector for the element to scroll.
    """
    query= f'''document.querySelector("{querySelection}").scrollBy(0,{random.randint(500,1500)})'''
    try:
        driver.execute_script(query)
    except:
        pass
       
def move_mouse_cursor(x_offset,y_offset):
    """
    Moves the mouse cursor by the specified offset.

    Args:
    x_offset (int): The horizontal offset to move the cursor.
    y_offset (int): The vertical offset to move the cursor.
    """
    action = ActionChains(driver)
    action.move_by_offset(x_offset,y_offset).perform()

def do_click(xpath):
    """
    Clicks on an element specified by the XPath.

    Args:
    xpath (str): The XPath of the element to click.
    """
    wait.until(EC.visibility_of_element_located((By.XPATH,xpath))).click()

def send_key(xpath,text):
    """
    Sends keys to an element specified by the XPath.

    Args:
    xpath (str): The XPath of the element to send keys to.
    text (str): The text to send.
    """
    wait.until(EC.visibility_of_element_located((By.XPATH,xpath))).send_keys(text)

def get_element(xpath):
    """
    Retrieves an element specified by the XPath with waiting.

    Args:
    xpath (str): The XPath of the element to retrieve.

    Returns:
    WebElement: The WebElement found by the XPath.
    """
    return wait.until(EC.visibility_of_element_located((By.XPATH,xpath)))

def get_element_text_without_wait(xpath):
    """
    Retrieves the text of an element specified by the XPath without waiting.

    Args:
    xpath (str): The XPath of the element.

    Returns:
    str: The text of the element.
    """
    return driver.find_element(By.XPATH,xpath).text

def get_element_src_without_wait(xpath):
    """
    Retrieves the 'href' attribute of an element specified by the XPath without waiting.

    Args:
    xpath (str): The XPath of the element.

    Returns:
    str: The 'href' attribute of the element.
    """
    return driver.find_element(By.XPATH,xpath).get_attribute('href')

def get_element_text(xpath):
    """
    Retrieves the text of an element specified by the XPath with waiting.

    Args:
    xpath (str): The XPath of the element.

    Returns:
    str: The text of the element.
    """
    return wait.until(EC.visibility_of_element_located((By.XPATH,xpath))).text

def is_element_exist(xpath):
    """
    Checks if an element specified by the XPath exists.

    Args:
    xpath (str): The XPath of the element.

    Returns:
    WebElement: The WebElement if it exists.
    """
    return driver.find_element(By.XPATH,xpath)

def get_elements(xpath):
    """
    Retrieves all elements specified by the XPath.

    Args:
    xpath (str): The XPath of the elements.

    Returns:
    list: A list of WebElements found by the XPath.
    """
    return wait.until(EC.visibility_of_all_elements_located((By.XPATH,xpath)))

if __name__ == '__main__':
    # global driver
    # global wait
    driver,wait = Driver(WAIT_TIME)
