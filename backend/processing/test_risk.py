import json
from pathlib import Path

from backend.processing.event_extractor import EventExtractor
from backend.processing.risk_analyzer import RiskAnalyzer

news_file = sorted(Path("data/raw/news").glob("*.json"))[-1]

with open(news_file, "r", encoding="utf-8") as f:
    news = json.load(f)

article = news["articles"][0]

event = EventExtractor().extract(article)

risk = RiskAnalyzer().analyze(event)

print(event)
print(risk)