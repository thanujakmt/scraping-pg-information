"""
This file contains all xpath related to google my business

"""


from niche_details import location

# Google Maps Searching Xpaths

Search_Google_Maps = "//input[@id='searchboxinput']"
Searchbox_Search_Button= "//button[@id='searchbox-searchbutton']"


Nearby_Button = "//div[contains(text(),'Nearby')]"
Select_first_Location = "(//a[@class='hfpxzc'])[1]"
Select_location_icon = "//img[@class='hCgzhd']"

scroll_jQuery = f'''div[aria-label='Results for {location}']'''
End_Of_The_List = "//span[@class='HlvSq']"

# Gmp_Business_Elements = "//div[@role='article']//a"
Gmp_Business_Elements = "//a[@class='hfpxzc']"


# Google My Business Elements Xpaths
gmb_category_type = "//button[@jsaction='pane.rating.category']"
photos_xpath = "//div[@class='YkuOqf']"
business_xpath = "//h1[contains(@class,'DUwDvf')]"
rating_xpath = "(//div[@class='LBgpqf']//span)[1]/span[1]"
reviews_count_xpath = "//div[@class='tAiQdd']//div[@class='LBgpqf']//div[@class='F7nice ']/span[2]"
address_xpath = "//button[@data-item-id='address']"
website_xpath = "//a[@data-item-id='authority']"
tele_phone_xpath = "(//button[@data-tooltip='Copy phone number'])[1]" 
tele_phone_xpath_1 = "//a[@data-tooltip='Call phone number']"
