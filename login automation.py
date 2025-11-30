from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
import time
import csv
# Setup WebDriver
driver = webdriver.Chrome()


driver.maximize_window()
driver.get("https://github.com/login")
 # Update with the actual login URL

# Login Automation
driver.find_element(By.ID, 'login_field').send_keys('zaidroshan10@gmail.com')
driver.find_element(By.ID, 'password').send_keys('Memon1001')
driver.find_element(By.NAME, "commit").click()


time.sleep(3)
driver.get("https://github.com/zaid5-coder")  # <-- ADD THIS
time.sleep(3)

# Scraping repos
repos = driver.find_elements(By.CSS_SELECTOR, "h3 a[href*='zaidroshan10/']")  
# Adjust the href filter to your username

repo_names = [repo.text.strip() for repo in repos if repo.text.strip() != ""]

data_list = []

# Save data to CSV
with open('dashboard_data.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    for data in data_list:
        writer.writerow([data])
# Add any additional interactions or data extraction as needed
time.sleep(5)  # Wait for the page to load after login
driver.quit()  # Close the browser # Simulate pressing Enter to submit the form





