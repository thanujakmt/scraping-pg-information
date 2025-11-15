"""
This file manages the data.csv and current_running_location.txt files, cleaning existing data and appending new records

"""
import re

# ==================== Removes non-ASCII ==========================================

def clean_text(text):
    """
    Removes non-ASCII characters and trims whitespace.
    """
    if not isinstance(text, str):
        return text
    # Remove all control characters or non-ASCII symbols
    return re.sub(r'[^\x20-\x7E]', '', text).strip()


# ============================ storing the data in csv file =========================

def store_data_in_data_csv_file(file_name,values_string):
    """
    Appends data to a CSV file.

    Args:
    file_name (str): The name of the CSV file to which data will be appended.
    values_string (str): The string of data to append to the file.
    """
     
    with open(file_name,'a') as f:
        f.write(values_string)
    f.close()

# ============================ fetching the data from csv file and reading one line ==================

# def get_data_from_data_csv_file(file_name):
#     """
#     Reads the data from a CSV file.

#     Args:
#     file_name (str): The name of the CSV file from which data will be read.

#     Returns:
#     str: The first line of data from the file.
#     """

#     with open(file_name,'r') as f:
#         data = f.readline()
#     f.close()
#     return data

def get_data_from_data_csv_file(file_name):
    with open(file_name, 'r', encoding='utf-8') as f:
        data = f.read()

    # Clean each value in the VALUES tuple
    cleaned_data = clean_text(data)
    return cleaned_data

# =============================== store location in current runing location txt file ==================================

def store_location_in_current_runing_location_txt_file(file_name,location):

    """
    Store a location to the current running location text file.

    Args:
    file_name (str): The name of the text file to which the location will be appended.
    location (str): The location data to append to the file.
    """
    with open(file_name,'a') as f:
        f.write(str(location))
    f.close()

# =============================== get current runing location from current runing location txt file ====================

def get_current_runing_location_from_current_runing_location_txt_file(file_name):

    """
    Reads and returns the current running location from a text file.

    Args:
    file_name (str): The name of the text file from which to read the location data.

    Returns:
    list: The list of pending locations read from the file, or an empty list if no data is available.
    """


    with open(file_name,'r') as f:
        data = f.readlines()
    f.close()
    # data =  data.replace('[','').replace(']','').split(", ")
    if len(data)>=1:
        print("Pending locations is available..")
        return eval(data[0])
    else:
        print("Not having any panding location")
        return []

# ================================ delete current runing location from current runing location txt file ======================

def delete_current_runing_location_from_current_runing_location_txt_file(file_name):

    """
    Clears the content of the current running location text file.

    Args:
    file_name (str): The name of the text file to clear.
    """
    with open(file_name,'w') as f:
        pass
    f.close()

# ============================= deleting the data in csv file ===========================

def delete_data_from_data_csv_file(file_name):
    """
    Clears the content of a data CSV file.

    Args:
    file_name (str): The name of the CSV file to clear.
    """

    with open(file_name,'w') as f:
        pass
    f.close()

if __name__ == '__main__':

    file_name = 'current_runing_location.txt'
    get_current_runing_location_from_current_runing_location_txt_file(file_name)
















