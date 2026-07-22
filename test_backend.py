import requests
import json

BASE_URL = "http://127.0.0.1:8000"

# Test home
print("Testing / ...")
response = requests.get(BASE_URL)
print("Status:", response.status_code)
print("Response:", response.json())
print()

# Test /analyze-news
print("Testing /analyze-news ...")
payload = {
    "title": "Iran threatens to close Strait of Hormuz",
    "description": "Iran threatens to close the Strait of Hormuz which could severely disrupt global oil shipments."
}
response = requests.post(f"{BASE_URL}/analyze-news", json=payload)
print("Status:", response.status_code)
print("Response:", json.dumps(response.json(), indent=2))
