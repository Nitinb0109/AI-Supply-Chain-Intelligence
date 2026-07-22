import json
from pathlib import Path

from backend.processing.event_extractor import EventExtractor

news_file = sorted(Path("data/raw/news").glob("*.json"))[-1]

with open(news_file, "r", encoding="utf-8") as f:
    news = json.load(f)

extractor = EventExtractor()

article = news["articles"][0]

event = extractor.extract(article)

print(json.dumps(event, indent=4))