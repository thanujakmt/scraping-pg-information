
"""
This is the main file, handles the actions related to scraping Google My Business data.

Overview:

This script retrieves all relevant information from Google My Business for a specific niche.

"""

# ======================= packages ========================================

from selenium_webdriver_action import *
from niche_details import *
from x_paths import *
import time
from file_handler import *
from retry import retry
from selenium.common.exceptions import NoSuchElementException, NoSuchWindowException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from driver import Driver
from niche_details import WAIT_TIME
import random
import re
from selenium_webdriver_action import *
import pandas as pd

# ======================= searching loction ===============================

@retry(tries=3)
def search_niche_in_specific_location(city,location):
    """
    Searches for a niche in a specific location using Google Maps.

    Args:
    niche (str): The niche to search for.
    location (str): The location to search in.
    """

    open_website(url = GOOGLE_MAP_URL)
    move_mouse_cursor(76,29)
    send_key(xpath = Search_Google_Maps, text= city)
    time.sleep(3)
    do_click(xpath = Searchbox_Search_Button)
    try:   
        time.sleep(3) 
        do_click(xpath = Nearby_Button)
    except:
        try:
            do_click(xpath = Select_first_Location)
            time.sleep(3) 
            do_click(xpath = Nearby_Button)
        except:
            try:
                open_website(url = GOOGLE_MAP_URL)      
                move_mouse_cursor(76,29)
                send_key(xpath = Search_Google_Maps, text = city)
                do_click(xpath = Select_location_icon)
                time.sleep(3) 
                do_click(xpath = Nearby_Button)
            except:
                return "Not having Data"
                
    time.sleep(3)
    send_key(xpath = Search_Google_Maps, text = location)
    do_click(xpath = Searchbox_Search_Button)
    move_mouse_cursor(-76,-29)
    move_mouse_cursor(100,100)
    time.sleep(5)
    try:
        do_vertical_scroll(scroll_jQuery)
    except Exception as e:
        return e

    End_Element = True

    while End_Element:
        do_vertical_scroll(scroll_jQuery)
       
        time.sleep(2)
        try:
            # end_ele = is_element_exist(xpath = End_Of_The_List)
            # print(end_ele)
            if is_element_exist(xpath = End_Of_The_List):
                
                print(is_element_exist(xpath = End_Of_The_List).text)
                End_Element = False
        except Exception as e:
                e = str(e)
                if 'target window already closed' in e:
                    raise NoSuchWindowException
                End_Element = True
    time.sleep(5)
    

# ======================== get google my business links =====================================

def get_google_my_business_links():
    """
    Retrieves Google My Business links from the search results.

    Returns:
    list: A list of URLs of the Google My Business listings.
    """

    GMP_URL_List = []
    business_elements = get_elements(xpath= Gmp_Business_Elements)
    for business in business_elements:
        GMP_URL_List.append(business.get_attribute('href'))
    return GMP_URL_List

# ======================== get single google my business link =====================================

def get_google_my_business_link():
    """
    Retrieves Google My Business link from the search results.

    Returns:
    list: A list of URLs of the Google My Business listings.
    """

    business_element = get_element(xpath= Gmp_Business_Elements)
    return business_element

# ======================== sanitize the data =========================================
def sanitize(text):
    if not text:
        return None
    text = re.sub(r'[^\x20-\x7E]', '', str(text))  # Remove non-ASCII characters
    text = text.replace("'", "''")  # Escape single quotes for SQL
    return text.strip()


# ======================= getting each data ================================= 

def get_each_google_my_business_details(gmb_url):
    """
    Retrieves details for a specific Google My Business listing.

    Args:
    gmb_url (str): The URL of the Google My Business listing.
    category (str): The category of the business.
    pincode (int): The pincode of the location.
    country_code (int): The country code.
    country (str): The country name.
    state_code (int): The state code.
    state (str): The state name.
    district_code (int): The district code.
    district (str): The district name.
    city (str): The city name.
    """

    open_website(gmb_url)
    
    move_mouse_cursor(100,100)
    
    try:
        photos = int(get_element_text_without_wait(xpath = photos_xpath).replace(" photos",''))
    except:
        photos = 1
    try:
        business_name = str(get_element_text_without_wait(xpath = business_xpath)).replace("'","").replace('"','')
    except:
        business_name = "None"
    try:
        rating = float(get_element_text_without_wait(xpath = rating_xpath))
    except:
        rating = 0
    try:
        reviews = int(str(get_element_text_without_wait(xpath = reviews_count_xpath)).replace('(','').replace(')',''))
    except:
        reviews = 0
    try:
        address = str(get_element_text_without_wait(xpath = address_xpath)).replace("'","").replace('"','')
    except:
        address = "None"
    try:
        website = get_element_src_without_wait(xpath = website_xpath)
    except:
        website = 'None'
    try:
        telephone = get_element_text_without_wait(xpath = tele_phone_xpath)
    except:
        telephone = 'None'
    
    data = [business_name,photos,rating,reviews,address,website,telephone]
    data_dict = {"PG_name" : sanitize(business_name) ,
                 "photos" : photos,
                 "rating" : rating,
                 "reviews" : reviews,
                 "address" : sanitize(address),
                 "website" : sanitize(website),
                 "telephone" : sanitize(telephone),
                 "gmb_url" : sanitize(gmb_url)}
    # values_string = f""",('{website}','{business_name}',{rating},'{telephone}','{address}',{photos},{reviews},'{pincode}','{category}','{gmb_category}','{country}','{state}','{district}','{gmb_url}',1,{country_code},{state_code},{district_code},'{city}')"""
    # store_data_in_data_csv_file(file_name = data_csv,values_string = values_string)
    print(data_dict)
    move_mouse_cursor(-100,-100)
    return data_dict

# ======================= main function declaration =========================

@retry()
def main():
    global driver, wait

    all_data = []  # store all scraped data here

    try:
        # driver, wait = Driver(WAIT_TIME)
        try:
            search_niche_in_specific_location(City, location)

            try:
                try:
                    GMP_URL_List = get_google_my_business_links()
                except Exception as e:
                    print(f"⚠️ Error fetching links: {e}")
                    GMP_URL_List = []
            except Exception:
                GMP_URL_List = [get_google_my_business_link()]

            if not GMP_URL_List:
                print("⚠️ No GMB links found.")
                return

            unique_gmb_url = []
            count = 0

            # ---------------- Checking Duplicates ----------------
            for gmb_url in GMP_URL_List:
                if gmb_url not in unique_gmb_url:
                    unique_gmb_url.append(gmb_url)

            print(f"\n✅ Total Unique Businesses Found: {len(unique_gmb_url)}")

            # ---------------- Scraping Each Business ----------------
            for count, gmb_url in enumerate(unique_gmb_url, start=1):
                print(f"\n🔹 Scraping business {count}/{len(unique_gmb_url)}: {gmb_url}")
                try:
                    data = get_each_google_my_business_details(gmb_url)
                    if data:
                        all_data.append(data)
                        print("✅ Data collected successfully")
                    else:
                        print("⚠️ Empty data skipped")
                except Exception as e:
                    print(f"⚠️ Error scraping {gmb_url}: {e}")

            # ---------------- Convert to Excel ----------------
            if all_data:
                df = pd.DataFrame(all_data)
                timestamp = time.strftime("%Y%m%d_%H%M%S")
                file_name = f"GMB_Data_{City}_{timestamp}.xlsx"
                df.to_excel(file_name, index=False)
                print(f"\n✅ All data successfully saved to: {file_name}")
            else:
                print("⚠️ No data collected to save.")

        except Exception as e:
            print(f"❌ Location Not Having Data: {e}")

    except Exception as e:
        print(f"❌ Error in main: {e}")

    finally:
        close_driver()

if __name__ == '__main__':
    main()
    