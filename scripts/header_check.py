import sys
import requests

SECURITY_HEADERS = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
]

def check_headers(url):
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    r = requests.get(url, timeout=10)
    print(f"\nScanning: {url} (Status: {r.status_code})\n")
    for h in SECURITY_HEADERS:
        if h in r.headers:
            print(f"[PASS] {h}")
        else:
            print(f"[MISSING] {h} -> Risk: Needs Fix")

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "https://example.com"
    check_headers(target)
