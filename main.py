from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from dotenv import load_dotenv
import undetected_chromedriver as uc
import time
import requests
import os

# Getting The form and data source urls
load_dotenv()
url = os.getenv("scrape_url")
form_url = os.getenv("form_url")
# Using beautiful soup to gather elements from data source- beautiful soup setup
response = requests.get(url)
html = response.text
soup = BeautifulSoup(html, "html.parser")
# Getting the list of price,address,link elements
price_element = soup.find_all(class_="PropertyCardWrapper__StyledPriceLine")
address_element = soup.find_all("address")
all_link_elements = soup.select(".StyledPropertyCardDataArea-anchor")

final_price = []
final_address = []
final_link = []
# Getting the list into our code
for raw_price in price_element:
    price_as_text = raw_price.get_text()
    clean_price = price_as_text.split("+")[0].split("/")[0].strip()
    final_price.append(clean_price)

for raw_address in address_element:
    clean_address = raw_address.get_text().strip()
    final_address.append(clean_address)

for link in all_link_elements:
    href = link["href"]
    final_link.append(href)

# Setting up selenium and uc
user_data_path =os.getenv("DATA_PATH")
options = uc.ChromeOptions()
options.add_argument(f"--user-data-dir={user_data_path}")
driver = uc.Chrome(options=options)
driver.get(form_url)

for i in range(0, len(final_price)):
    wait = WebDriverWait(driver, 15)
    price_element_location = driver.find_element(By.XPATH,
                                                 '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')
    price_element_location.send_keys(final_price[i])

    address_element_location = driver.find_element(By.XPATH,
                                                   '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input')
    address_element_location.send_keys(final_address[i])

    link_element_locater = driver.find_element(By.XPATH,
                                               '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input')
    link_element_locater.send_keys(final_link[i])

    submit_button_locater = driver.find_element(By.XPATH,
                                                '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span/span')
    submit_button_locater.click()

    wait = WebDriverWait(driver, 10)
    submit_another = wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div[2]/div[1]/div/div[4]/a')))
    submit_another.click()
input("Enter something in terminal to terminate")





