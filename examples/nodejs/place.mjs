// Get place details and its data ID with the ScrapeBadger Google Maps Reviews Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/place.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/get-place-details

const params = new URLSearchParams({
  place_id: 'ChIJb8Jg9pZYwokR-qHGtvSkLzs',
});

const response = await fetch(`https://scrapebadger.com/v1/google/maps/place?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
