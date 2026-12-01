#!/usr/bin/env bash
# Get the next page of reviews with the ScrapeBadger Google Maps Reviews Scraper API.
# `next_page_token` is `pagination.next` from the first page (the newest-reviews example
# above). Repeat with each new `pagination.next` until it is `null` to collect every
# review.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/reviews-next-page.sh
# Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/get-place-reviews

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/google/maps/reviews" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'data_id=0x89c25896f660c26f:0x3b2fa4f4b6c6a1fa' \
  --data-urlencode 'sort_by=newestFirst' \
  --data-urlencode 'results=20' \
  --data-urlencode 'next_page_token=Ci8IARInCgoAP72F3QmTj___EhBoTHYIFOFK6LrGchgAAAAAGgf_Al3QmTj_GAAiAA'
