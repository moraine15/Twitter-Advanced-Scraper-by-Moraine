import os
import requests
import pandas as pd
import time

def print_signature():
    """
    Menampilkan tanda tangan digital pembuat script.
    """
    print("\n" + "="*60)
    print("""
  __  __  ___  ____      _    ___ _   _ _____ 
 |  \/  |/ _ \|  _ \    / \  |_ _| \ | | ____|
 | |\/| | | | | |_) |  / _ \  | ||  \| |  _|  
 | |  | | |_| |  _ <  / ___ \ | || |\  | |___ 
 |_|  |_|\___/|_| \_\/_/   \_\___|_| \_|_____|
    """)
    print("="*60)
    print(" [✓] DATA SCRAPING COMPLETED SUCCESSFULLY")
    print(" [✓] Coded & maintained by: Moraine")
    print(" [✓] GitHub: https://github.com/moraine15")
    print("="*60 +"\n")

def scrape_twitter_data():
    """
    Fungsi utama untuk melakukan scraping data Twitter.
    """
    
    # ---------------------------------------------------------
    # KONFIGURASI PENGGUNA
    # ---------------------------------------------------------
    blipbird = os.getenv("SCRAPER_X_PROVIDER") == "blipbird"
    key_name = "BLIPBIRD_API_KEY" if blipbird else "TWITTERAPI_IO_KEY"
    api_key = os.getenv(key_name, "").strip()
    if not api_key:
        print(f"[!] Atur {key_name} sebelum menjalankan scraper.")
        return
    TARGET_TOTAL = 500             # Jumlah target tweet
    OUTPUT_FILE = "hasil_scraping.xlsx" # Nama file output

    # Kata kunci pencarian (Bisa diganti apa saja: Bencana, Kripto, Kuliner, dll)
    keywords = [
        '"keyword_satu"', 
        '"keyword_dua"', 
        '"keyword_tiga"'
    ]
    
    host = "api.blipbird.com" if blipbird else "api.twitterapi.io"
    url = f"https://{host}/twitter/tweet/advanced_search"

    # ---------------------------------------------------------
    # LOGIKA PROGRAM
    # ---------------------------------------------------------
    query_string = " OR ".join(keywords)

    print(f"[*] Memulai proses scraping...")
    print(f"[*] Target Data: {TARGET_TOTAL}")
    print(f"[*] Query Pencarian: {query_string}\n")

    headers = {
        "X-API-Key": api_key,
        "Content-Type": "application/json"
    }

    all_tweets_data = []
    next_cursor = None
    fetched_count = 0
    seen_cursors = set()
    retries = 0

    while fetched_count < TARGET_TOTAL:
        payload = {
            "query": query_string,
            "limit": 20,
            "language": "id"
        }

        if blipbird:
            payload = {"query": f"({query_string}) lang:id", "queryType": "Latest"}
        if next_cursor:
            payload["cursor"] = next_cursor

        try:
            print(f" -> Sedang mengambil data... (Total terkumpul: {fetched_count})")

            response = requests.get(url, headers=headers, params=payload, timeout=30, allow_redirects=False)

            # --- Handle Rate Limit (429) ---
            if response.status_code == 429:
                if retries >= 3:
                    print(" [!] Batas percobaan ulang tercapai.")
                    break
                retries += 1
                print(" [!] Terkena batas kecepatan (Rate Limit). Menunggu 15 detik...")
                time.sleep(15)
                continue 

            # --- Handle Sukses (200) ---
            if response.status_code == 200:
                retries = 0
                data = response.json()
                tweets = data.get('tweets', [])

                if not tweets:
                    print(" [!] Tidak ada data lagi yang ditemukan.")
                    break

                for tweet in tweets[:TARGET_TOTAL - fetched_count]:
                    user_data = tweet.get("author") or tweet.get("user") or {}
                    username = user_data.get("userName") or user_data.get("username")
                    tweet_id = tweet.get("id") or tweet.get("id_str")
                    tweet_info = {
                        'Username': username,
                        'Nama Akun': user_data.get('name'),
                        'Tanggal': tweet.get('createdAt') or tweet.get('created_at'),
                        'Isi Tweet': tweet.get('text'),
                        'Likes': tweet.get('likeCount', tweet.get('favorite_count', 0)),
                        'Retweets': tweet.get('retweetCount', tweet.get('retweet_count', 0)),
                        'Url': tweet.get('url') or f"https://twitter.com/{username}/status/{tweet_id}"
                    }
                    all_tweets_data.append(tweet_info)

                fetched_count = len(all_tweets_data)
                new_cursor = data.get('next_cursor')
                has_next = data.get('has_next_page')

                if new_cursor in seen_cursors or fetched_count >= TARGET_TOTAL:
                    break
                if new_cursor and has_next:
                    seen_cursors.add(new_cursor)
                    next_cursor = new_cursor
                else:
                    print(" [!] Halaman terakhir telah dicapai.")
                    break

                time.sleep(6) # Jeda wajib 6 detik

            else:
                print(f" [X] Gagal mengambil data. Kode Status: {response.status_code}")
                break

        except Exception as e:
            print(f" [X] Terjadi kesalahan internal: {e}")
            break

    # ---------------------------------------------------------
    # PENYIMPANAN & FINALISASI
    # ---------------------------------------------------------
    print(f"\n[*] Selesai! Total data berhasil diambil: {len(all_tweets_data)}")
    
    if all_tweets_data:
        print(f"[*] Menyimpan data ke dalam file: {OUTPUT_FILE}...")
        try:
            df = pd.DataFrame(all_tweets_data)
            df.to_excel(OUTPUT_FILE, index=False)
            print("[*] File berhasil disimpan.")
            
            # Tampilkan Tanda Tangan Keren
            print_signature()
            
        except Exception as e:
            print(f" [X] Gagal menyimpan file Excel: {e}")
    else:
        print("[!] Tidak ada data yang dapat disimpan.")

if __name__ == "__main__":
    scrape_twitter_data()