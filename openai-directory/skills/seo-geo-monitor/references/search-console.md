# Search Console access

Free. The user needs to be an owner or user of the property.

## 1. Property

No property yet: open https://search.google.com/search-console, add a **Domain** property and put
the TXT record it shows into the DNS of the domain. Data starts collecting from verification.

## 2. Token

The user creates it in the browser, in Google's OAuth 2.0 Playground
(https://developers.google.com/oauthplayground):

1. Step 1, "Input your own scopes": `https://www.googleapis.com/auth/webmasters.readonly`, and for
   GA4 also `https://www.googleapis.com/auth/analytics.readonly`. Authorize with the Google account
   that has access to the property.
2. Step 2, "Exchange authorization code for tokens".
3. Give the access token to the agent. It takes the place of `YOUR_ACCESS_TOKEN` in requests.

The token lasts about an hour: create a new one when you get HTTP 401.

## Errors

| Response | Meaning |
|---|---|
| 401 | token expired or wrong: create a new one |
| 403, "quota project" | send the header `x-goog-user-project: <your project id>` |
| 403, "API has not been used" | enable the API (step 2) |
| 403, "insufficient permission" | this Google account has no access to the property, or the property name differs: use the exact string from the list of sites |

## What the requests give

- `performance`: clicks, impressions, CTR, position. Data is usually 2 to 3 days late, dates are in
  Pacific Time, and the API returns top rows rather than every row.
- `generativeAi`: only generative AI features of Google Search (AI Overviews, AI
  Mode). Available from 2026-05-18, without position.
- `inspect`: whether the address is indexed, the canonical Google chose, the last crawl. About 2000
  requests per property per day.
- `sitemaps`: submitted sitemaps, last read, errors and warnings.
