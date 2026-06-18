# Task 3 - Write a Program to Extract this Data

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
import json
from time import sleep

url = "https://durhamcounty.bibliocommons.com/v2/search?query=learning%20spanish&searchType=smart"

driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install())
)
driver.get(url)
sleep(3)
book_entries = driver.find_elements(
    By.CSS_SELECTOR,
    "li.row.cp-search-result-item"
)

print("Number of book entries found:", len(book_entries))

results = []

for book in book_entries:
    title_entry = book.find_element(
        By.CSS_SELECTOR,
        "h3.cp-title"
    )
    title = title_entry.text

    author_entries = book.find_elements(
        By.CSS_SELECTOR,
        ".cp-author-link"
    )

    authors = []

    for author in author_entries:
        authors.append(author.text)

    author_text = "; ".join(authors)

    format_div = book.find_element(
        By.CSS_SELECTOR,
        "div.manifestation-item-format-info-wrap"
    )

    format_entry = format_div.find_element(
        By.CSS_SELECTOR,
        "span"
    )

    format_year = format_entry.text

    book_dict = {
        "Title": title,
        "Author": author_text,
        "Format-Year": format_year
    }

    results.append(book_dict)

df = pd.DataFrame(results)
df.to_csv("get_books.csv", index=False)

with open("get_books.json", "w") as json_file:
    json.dump(results, json_file, indent=4)
print(df)

driver.quit()