"""Get place details and its data ID with the ScrapeBadger Google Maps Reviews Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/place.py
Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/get-place-details
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

response = requests.get(
    "https://scrapebadger.com/v1/google/maps/place",
    headers={"X-API-Key": API_KEY},
    params={
        "place_id": "ChIJb8Jg9pZYwokR-qHGtvSkLzs",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
