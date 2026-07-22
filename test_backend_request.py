import requests
import json

BASE_URL = "http://127.0.0.1:8001"

print("Testing / endpoint...")
response = requests.get(BASE_URL)
print(f"Status code: {response.status_code}")
print(f"Response: {json.dumps(response.json(), indent=2)}")
print("\n" + "="*50 + "\n")

print("Testing /analyze-news endpoint...")
payload = {
    "title": "Iran threatens to close Strait of Hormuz",
    "description": "Iran threatens to close the Strait of Hormuz which could severely disrupt global oil shipments."
}

try:
    response = requests.post(f"{BASE_URL}/analyze-news", json=payload, timeout=60)
    print(f"Status code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"Error: {e}")
