#!/usr/bin/env bash
# Get the lowest-rated reviews with the ScrapeBadger Google Maps Reviews Scraper API.
# The lowest-rated reviews of a second place, The Plaza hotel in New York.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/reviews-lowest.sh
# Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/get-place-reviews

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/google/maps/reviews" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'data_id=0x89c258f07d5da561:0x61f6aa300ba8339d' \
  --data-urlencode 'sort_by=ratingLow'
