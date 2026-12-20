# 🐦 Twitter Advanced Scraper (No Official API Required)

  

A robust, lightweight Python tool to harvest historical tweets based on specific keywords. Unlike standard scrapers that get blocked easily, this tool includes **smart rate-limit handling** and **automatic pagination**, ensuring you get thousands of data points without crashing.

Perfect for Sentiment Analysis, Market Research, OSINT, or Academic Research.

## ✨ Key Features

  * **🚫 Anti-Rate Limit Logic:** Automatically pauses when the API hits the limit (429 Error) and resumes safely.
  * **🔄 Auto-Pagination:** Crawls back in time automatically until your target count is met.
  * **📊 Excel Export:** Saves clean data directly to `.xlsx` (No messy JSON conversion needed).
  * **🌍 Multi-Keyword Support:** Search using OR logic (e.g., "keyword1" OR "keyword2").
  * **🛡️ Safe Delays:** Includes built-in sleep timers to keep your IP safe.

-----

## 🚀 Getting Started

Follow these steps to get the scraper running in minutes.

### 1\. Prerequisites

Use Python 3 with the packages below.

### 2. Choose an X search provider

[TwitterAPI.io](https://twitterapi.io/) permanently closed on 2026-12-19. The legacy path reads `TWITTERAPI_IO_KEY`. To use Blipbird, set `SCRAPER_X_PROVIDER=blipbird` and `BLIPBIRD_API_KEY` in the environment. Unset both to roll back. Never put a key in the script.

### 3\. Installation

Clone this repository or download the script:

```bash
git clone https://github.com/YOUR_USERNAME/twitter-advanced-scraper.git
cd twitter-advanced-scraper
```

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

> **Note:** If you don't have a `requirements.txt`, simply run:
> `pip install requests pandas openpyxl`

-----

## ⚙️ Configuration

Open the `twitter_scraper.py` file in your favorite code editor (VS Code, PyCharm, Notepad++).

### Step 1. Check the search settings

Blipbird uses Latest search with `lang:id`. Results are billed per post returned, including the unused part of the final page. `TARGET_TOTAL` caps the rows written to Excel. Rate-limit retries stop after three retries per page.

### Step 2: Set Your Target & Keywords

Customize what you want to search for. You can search for **anything** (Politics, K-Pop, Tech, Disasters, etc.).

```python
TARGET_TOTAL = 1000  # How many tweets do you want?
OUTPUT_FILE = "crypto_trends.xlsx" # Name your output file

# Define your search terms
keywords = [
    "bitcoin", 
    "ethereum", 
    '"crypto crash"',  # Use double quotes inside single quotes for exact phrases
    "blockchain"
]
```

-----

## 🏃‍♂️ Usage

Once configured, simply run the script:

```bash
python twitter_scraper.py
```

**What happens next?**

1.  The script will print the progress in the terminal.
2.  If it hits a rate limit, it will say `[!] Rate Limit Hit. Waiting 15 seconds...` (This is normal, just let it wait).
3.  Once finished, check your folder for the `.xlsx` file.

-----

## 📂 Output Format

The resulting Excel file will contain the following columns:

  * **Username**: Twitter handle (e.g., @elonmusk)
  * **Account Name**: Display name
  * **Date**: Timestamp of the tweet
  * **Tweet Content**: The actual text
  * **Likes**: Count
  * **Retweets**: Count
  * **URL**: Direct link to the tweet

-----

## ⚠️ Disclaimer

This tool is for educational and research purposes only. Please respect the privacy of users and adhere to the Terms of Service of the data provider.

-----

**Happy Scraping\! 🕵️‍♂️**
