from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep

# Input credentials and URL
username = input("Enter The Username: ")
password = input("Enter The Password: ")
url = input("Enter The URL: ")

# Path to ChromeDriver
path = "C:/Users/Shreedhar/OneDrive/Desktop/Python/ChromeDriver/chromedriver-win64/chromedriver.exe"
service = Service(path)
driver = webdriver.Chrome(service=service)

# Open the URL
driver.get(url)

try:
    # Wait until the email field is loaded
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, "session_key")))
    
    # Locate fields and button
    email_field = driver.find_element(By.NAME, "session_key")
    password_field = driver.find_element(By.NAME, "session_password")
    
    # Wait until the sign-in button is clickable
    sign_in_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "btn__primary--large")))
    
    # Send credentials
    email_field.send_keys(username)
    password_field.send_keys(password)
    
    # Click the sign-in button
    sign_in_button.click()
    
    print("Logged in Successfully")
    sleep(12)
    
except Exception as e:
    # Print the exception error message
    print(f"An error occurred: {e}")
    
finally:
    # Quit the browser
    driver.quit()
