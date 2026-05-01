"""
TASK 3 - Option C: Scrape the title of a fixed webpage and save it
Key Concepts: requests, re, file handling
"""

import re

try:
    import requests
except ImportError:
    print("Installing 'requests' library...")
    import subprocess
    subprocess.run(["pip", "install", "requests"], check=True)
    import requests


# Fixed webpage to scrape
TARGET_URL = "https://www.wikipedia.org"
OUTPUT_FILE = "scraped_title.txt"


def scrape_title(url=TARGET_URL):
    print(f"\n🌐 Fetching: {url}")

    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Extract title using regex
        match = re.search(r"<title>(.*?)</title>", response.text, re.IGNORECASE | re.DOTALL)

        if match:
            title = match.group(1).strip()
            # Clean HTML entities
            title = title.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
            print(f"✅ Page Title: {title}")
            return title
        else:
            print("⚠️  No <title> tag found.")
            return None

    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Check your internet connection.")
    except requests.exceptions.Timeout:
        print("❌ Request timed out.")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

    return None


def save_title(title, url, output_file=OUTPUT_FILE):
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"Web Scraping Result\n")
        f.write("=" * 40 + "\n")
        f.write(f"URL   : {url}\n")
        f.write(f"Title : {title}\n")
    print(f"💾 Saved to '{output_file}'")


if __name__ == "__main__":
    print("=" * 45)
    print("  🌐 Web Title Scraper - Task Automation")
    print("=" * 45)

    custom = input(f"\nUse default URL ({TARGET_URL})? (yes/no): ").lower().strip()

    if custom == "no":
        url = input("Enter URL (include https://): ").strip()
    else:
        url = TARGET_URL

    title = scrape_title(url)

    if title:
        save = input("\nSave result to file? (yes/no): ").lower().strip()
        if save == "yes":
            save_title(title, url)

    print("\nDone! 👋")