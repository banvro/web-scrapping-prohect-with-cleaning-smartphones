from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time 
import random

ser = Service("chromedriver.exe")

driver = webdriver.Chrome(service = ser)
time.sleep(random.uniform(1.2, 1.6))

driver.get("https://www.smartprix.com/mobiles")

time.sleep(random.uniform(1.2, 1.6))

driver.find_element(by = By.XPATH, value = "/html/body/div/main/aside/div/div[5]/div[2]/label[1]/input").click()
time.sleep(random.uniform(1.2, 1.6))
driver.find_element(by = By.XPATH, value = "/html/body/div/main/aside/div/div[5]/div[2]/label[3]/input").click()
time.sleep(random.uniform(1.2, 1.6))

old_height = driver.execute_script("return document.body.scrollHeight") # 10

print(old_height)

while True:
    driver.find_element(by = By.XPATH, value = "/html/body/div/main/div[1]/div[2]/div[3]").click()
    time.sleep(random.uniform(1.2, 1.6))

    new_height = driver.execute_script("return document.body.scrollHeight") # 40
    print("old heightt ---->", old_height)
    print("new heightt ---->", new_height)

    if old_height == new_height:
        break

    old_height = new_height # 40


html = driver.page_source

with open("smartprix_mobiles_data.html", "w", encoding = "utf-8") as file:
    file.write(html)

input("Press any key to quit the driver...")
driver.quit()