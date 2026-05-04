import requests

# Worldwide Secure Stream Nodes
URLS = [
    "https://github.io",
    "https://github.io",
    "https://github.io",
    "https://github.io"
]

def generate_global_stream():
    master_playlist = "#EXTM3U\n"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    
    for url in URLS:
        try:
            r = requests.get(url, headers=headers, timeout=10)
            if r.status_code == 200:
                # Cleaning protocol to ensure 0% error
                clean_content = r.text.replace("#EXTM3U", "").strip()
                master_playlist += clean_content + "\n"
        except:
            continue
    
    with open("live_global.m3u", "w", encoding='utf-8') as f:
        f.write(master_playlist)

if __name__ == "__main__":
    generate_global_stream()
  
