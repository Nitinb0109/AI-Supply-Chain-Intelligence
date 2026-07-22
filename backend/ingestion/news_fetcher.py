import json
import logging
from datetime import datetime
from pathlib import Path

import requests
from dotenv import load_dotenv
import os

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class NewsFetcher:

    def __init__(self):
        self.api_key = os.getenv("NEWS_API_KEY")
        self.base_url = os.getenv("NEWS_API_URL")

        self.output_dir = Path("data/raw/news")
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def fetch_news(self):

        params = {
            "q": (
                "oil OR crude OR LNG OR refinery "
                "OR OPEC OR shipping OR sanctions"
            ),
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": 20,
            "apiKey": self.api_key,
        }

        response = requests.get(
            self.base_url,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        return response.json()

    def save_news(self, news):

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        filepath = self.output_dir / f"news_{timestamp}.json"

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(news, f, indent=4)

        logging.info(f"News saved to {filepath}")

        return filepath


def main():

    fetcher = NewsFetcher()

    news = fetcher.fetch_news()

    path = fetcher.save_news(news)

    print(f"Saved successfully -> {path}")


if __name__ == "__main__":
    main()