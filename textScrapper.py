import requests
from bs4 import BeautifulSoup
import csv

URL = "https://jang.com.pk/"
#URL = "https://www.bbc.com/urdu"
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

print(f"Fetching data from: {URL}")

try:
    response = requests.get(URL, headers=HEADERS)

    response.raise_for_status()

    response.encoding = 'utf-8'
    html_content = response.text

    print("Page fetched successfully. Parsing HTML...")

    soup = BeautifulSoup(html_content, 'html.parser')

    headlines_tags = soup.find_all('h3')

    scraped_data = []

    if not headlines_tags:
        print("Warning: <h3> tags isn't present on the site.")
    else:
        print(f"Found {len(headlines_tags)} <h3> tags. Extracting text...")
        for tag in headlines_tags:
            text = tag.get_text().strip()

            if text:
                scraped_data.append(text)

    print("\n--- Scraped Headlines ---")
    if scraped_data:
        for i, headline in enumerate(scraped_data[:10]):
            print(f"{i + 1}: {headline}")
    else:
        print("No data extracted.")

    print("\nSaving data to headlines.txt...")
    with open('headlines.txt', 'w', encoding='utf-8') as f:
        for headline in scraped_data:
            f.write(headline + '\n')
    print("Saved to headlines.txt")

    print("Saving data to headlines.csv...")
    with open('headlines.csv', 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Headline'])
        for headline in scraped_data:
            writer.writerow([headline])
    print("Saved to headlines.csv")

    print("\nScraping complete!")

except requests.exceptions.HTTPError as err:
    print(f"HTTP Error: {err}")
except requests.exceptions.ConnectionError as err:
    print(f"Connection Error: {err}")
except Exception as err:
    print(f"An unexpected error occurred: {err}")