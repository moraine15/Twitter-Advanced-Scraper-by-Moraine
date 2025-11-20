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

Make sure you have **Python 3.x** installed. You will also need an API Key from `twitterapi.io` (Don't worry, it's easy).

### 2\. Get Your API Key

This tool uses a third-party API provider to bypass the expensive official Twitter/X Enterprise API.

1.  Go to **[TwitterAPI.io](https://twitterapi.io/)**.
2.  Sign up for an account (Free tier is available for testing).
3.  Navigate to your **Dashboard**.
4.  Copy your `API Key` (It usually looks like a long random string).
5.  Keep this key safe\!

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

### Step 1: Paste your API Key

Find the configuration section at the top and paste your key:

```python
# --- USER CONFIGURATION ---
API_KEY = "PASTE_YOUR_API_KEY_HERE" 
```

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
