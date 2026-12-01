"""Get the next page of reviews with the ScrapeBadger Google Maps Reviews Scraper API.

`next_page_token` is `pagination.next` from the first page (the newest-reviews example
above). Repeat with each new `pagination.next` until it is `null` to collect every
review.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/reviews-next-page.py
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
        "data_id": "0x89c25896f660c26f:0x3b2fa4f4b6c6a1fa",
        "sort_by": "newestFirst",
        "results": 20,
        "next_page_token": "Ci8IARInCgoAP72F3QmTj___EhBoTHYIFOFK6LrGchgAAAAAGgf_Al3QmTj_GAAiAA",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
