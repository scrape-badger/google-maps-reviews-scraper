"""Get the lowest-rated reviews with the ScrapeBadger Google Maps Reviews Scraper API.

The lowest-rated reviews of a second place, The Plaza hotel in New York.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/reviews-lowest.py
Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/get-place-reviews
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

response = requests.get(
    "https://scrapebadger.com/v1/google/maps/reviews",
    headers={"X-API-Key": API_KEY},
    params={
        "data_id": "0x89c258f07d5da561:0x61f6aa300ba8339d",
        "sort_by": "ratingLow",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
