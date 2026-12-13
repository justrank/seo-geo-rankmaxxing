# Bing Webmaster Tools

Free. Worth connecting: the Bing index feeds Copilot and part of the answers of other assistants.

1. https://www.bing.com/webmasters: sign in and add the site. "Import from Google Search Console"
   is the fastest way, otherwise verify with a DNS record, a file or a meta tag.
2. Sitemaps: submit the sitemap.
3. Settings (top right), API access, API key, Generate. One key per user, it covers all of the
   user's sites.
4. Give the key to the agent when it asks (`YOUR_API_KEY` in requests).


- A newly verified site returns empty lists for a few days.
- The key goes into the address of the request: do not paste command output with full URLs or log
  them. Delete the key in the same settings screen if it leaks.
- The web interface has an AI performance report (how often pages are cited in Copilot answers).
  Ask the user to open it and add the numbers to the report.
