from backend.services.intelligence_engine import IntelligenceEngine

article = {
    "title": "Iran threatens to close Strait of Hormuz",
    "description": "Officials warned that oil shipments through the Strait of Hormuz could be disrupted."
}

engine = IntelligenceEngine()

result = engine.analyze_news(article)

print(result)