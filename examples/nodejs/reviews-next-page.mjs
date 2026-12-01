// Get the next page of reviews with the ScrapeBadger Google Maps Reviews Scraper API.
//
// `next_page_token` is `pagination.next` from the first page (the newest-reviews example
// above). Repeat with each new `pagination.next` until it is `null` to collect every
// review.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/reviews-next-page.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/get-place-reviews

const params = new URLSearchParams({
  data_id: '0x89c25896f660c26f:0x3b2fa4f4b6c6a1fa',
  sort_by: 'newestFirst',
  results: '20',
  next_page_token: 'Ci8IARInCgoAP72F3QmTj___EhBoTHYIFOFK6LrGchgAAAAAGgf_Al3QmTj_GAAiAA',
});

const response = await fetch(`https://scrapebadger.com/v1/google/maps/reviews?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
