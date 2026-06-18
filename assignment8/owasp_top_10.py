# Task 6 - Scraping Structured Data

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
from time import sleep

url = "https://owasp.org/Top10/2025/"

driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install())
)

driver.get(url)
sleep(8)

top_10 = driver.find_elements(
    By.XPATH,
    '//*[@id="top-102025-list"]/following-sibling::ol[1]/li/a'
)

print("Number of vulnerabilities found:", len(top_10))

results = []

for vulnerability in top_10:
    vulnerability_dict = {
        "Title": vulnerability.text,
        "Link": vulnerability.get_attribute("href")
    }

    results.append(vulnerability_dict)

print(results)

df = pd.DataFrame(results)
df.to_csv("owasp_top_10.csv", index=False)

driver.quit()