import requests
import csv
from io import StringIO
from datetime import date, datetime
import time


# Multiple feed
feeds = [
    {"name": "Phishing.Database (main)", "url": "https://raw.githubusercontent.com/Phishing-Database/Phishing.Database/master/phishing-links-ACTIVE.txt", "type": "txt"},
    {"name": "Phishing.Database (mitchellkrogza)", "url": "https://raw.githubusercontent.com/mitchellkrogza/Phishing.Database/master/phishing-links-ACTIVE.txt", "type": "txt"},
    {"name": "Phishing Army Extended", "url": "https://phishing.army/download/phishing_army_blocklist_extended.txt", "type": "txt"},
    {"name": "URLhaus Phishing Tag", "url": "https://urlhaus.abuse.ch/downloads/text/?tag=phishing", "type": "txt"},
    {"name": "PhishTank CSV", "url": "http://data.phishtank.com/data/online-valid.csv", "type": "csv"},
    {"name": "PhishStats Recent", "url": "https://api.phishstats.info/api/phishing?_sort=-date&_limit=5000", "type": "json"}
]

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'Accept-Language': 'en-US,en;q=0.9,id;q=0.8',
    'Accept-Encoding': 'gzip, deflate, br',
    'Referer': 'https://www.google.com/',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'none',
    'Sec-Fetch-User': '?1'
}

# TLD Indonesia
tld_indonesia = [
    ".id", 
    ".co.id", 
    ".ac.id", 
    ".or.id",
    ".sch.id", 
    ".my.id", 
    ".web.id",
    ".biz.id", 
    ".net.id"
    ".go.id", 
    ".web.id", 
    ".ponpes.id", 
    ".desa.id",  
    ".mil.id",
    ".ᬩᬮᬶ.id",
    ".ai.id",
    ".kop.id"
    ]

def process_feed(feed_info):
    feed_url = feed_info["url"]
    feed_type = feed_info["type"]
    feed_name = feed_info["name"]
    
    for attempt in range(3):
        try:
            response = requests.get(feed_url, headers=headers, timeout=60)
            response.raise_for_status()
            
            filtered = []
            
            if feed_type in ["txt", "domains"]:
                for line in response.text.splitlines():
                    line = line.strip()
                    if not line or line.startswith('#'):
                        continue
                    url = line if feed_type == "txt" and line.startswith(('http://', 'https://')) else f"https://{line}"
                    url_lower = url.lower()
                    if any(url_lower.endswith(tld) for tld in tld_indonesia):
                        filtered.append(url)
            
            elif feed_type == "csv":
                import csv
                from io import StringIO
                f = StringIO(response.text)
                reader = csv.reader(f)
                next(reader, None)
                for row in reader:
                    if len(row) >= 2:
                        url = row[1].strip()
                        if url.startswith(('http://', 'https://')):
                            url_lower = url.lower()
                            if any(url_lower.endswith(tld) for tld in tld_indonesia):
                                filtered.append(url)
            
            elif feed_type == "json":
                data = response.json()
                for entry in data:
                    url = entry.get("url", "").strip()
                    if url and url.startswith(('http://', 'https://')):
                        url_lower = url.lower()
                        if any(url_lower.endswith(tld) for tld in tld_indonesia):
                            filtered.append(url)
            
            return filtered
        
        except Exception as e:
                    print(f"Attempt {attempt+1} gagal {feed_name}: {e}")
                    time.sleep(5)  # tunggu 5 detik sebelum retry
        print(f"{feed_name} gagal setelah retry.")
        return []

all_phish_id = []
print("Crawling multiple feed phishing TLD Indonesia...\n")

for feed in feeds:
    print(f"Checking {feed['name']} ...")
    phish = process_feed(feed)
    print(f"→ Ditemukan {len(phish)} URL TLD Indonesia")
    if phish:
        for u in phish[:15]:
            print(f"   {u}")
        if len(phish) > 15:
            print(f"   ... dan {len(phish)-15} lagi")
    print()
    all_phish_id.extend(phish)

unique_phish = sorted(list(set(all_phish_id)))

now = datetime.now()
timestamp_str = now.strftime("%Y-%m-%d_%H-%M-%S")  # contoh: 2026-01-05_14-30-22
filename = f"phishing_{len(unique_phish)}-data_tld_id_{timestamp_str}.txt"

print("=" * 60)
if unique_phish:
    print("\nDaftar lengkap:")
    for url in unique_phish:
        print(url)
else:
    print("\nSaat ini tidak ada yang aktif dengan TLD Indonesia. Coba lagi nanti!")

# Simpan ke file
with open(filename, "w", encoding="utf-8") as f:
    for url in unique_phish:
        f.write(url + "\n")
print("=" * 60)
print(f"TOTAL UNIQUE URL PHISHING TLD INDONESIA: {len(unique_phish)}")
print("-" * 60)
print(f"\nFile berhasil disimpan: {filename}")
print("-" * 60)
print("Selesai!")