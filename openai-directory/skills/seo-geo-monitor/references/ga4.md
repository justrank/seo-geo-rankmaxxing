# GA4: organic and AI traffic

Free. The user needs at least the Viewer role on the GA4 property.

## Access

1. Create an access token as in [search-console.md](search-console.md), with the
   `analytics.readonly` scope.
2. Property id: GA4, Admin, Property settings. A number, not the `G-` measurement id
   (`PROPERTY_ID` below).

If a request returns 403 and mentions a quota project, add
`-H "x-goog-user-project: <cloud project id>"`.

No command line: in GA4 open Reports, Acquisition, Traffic acquisition, pick the dimension
"Session default channel group" and compare the two periods.

## Sessions by channel

The channels `Organic Search` and `AI Assistant` are the two that matter here.

```bash
curl -s -X POST \
  "https://analyticsdata.googleapis.com/v1beta/properties/PROPERTY_ID:runReport" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" -H "Content-Type: application/json" \
  -d '{
    "dateRanges": [{"startDate": "28daysAgo", "endDate": "yesterday"},
                   {"startDate": "56daysAgo", "endDate": "29daysAgo"}],
    "dimensions": [{"name": "sessionDefaultChannelGroup"}],
    "metrics": [{"name": "sessions"}, {"name": "keyEvents"}]
  }'
```

## Which assistants send visits, and to which pages

Also catches AI referrals that are not in the `AI Assistant` channel.

```bash
curl -s -X POST \
  "https://analyticsdata.googleapis.com/v1beta/properties/PROPERTY_ID:runReport" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" -H "Content-Type: application/json" \
  -d '{
    "dateRanges": [{"startDate": "28daysAgo", "endDate": "yesterday"}],
    "dimensions": [{"name": "sessionSource"}, {"name": "landingPage"}],
    "metrics": [{"name": "sessions"}],
    "dimensionFilter": {"filter": {"fieldName": "sessionSource", "stringFilter": {
      "matchType": "PARTIAL_REGEXP",
      "value": "chatgpt|openai|perplexity|gemini|copilot|claude|deepseek|grok|mistral"}}},
    "orderBys": [{"metric": {"metricName": "sessions"}, "desc": true}],
    "limit": 100
  }'
```

Both numbers undercount: many assistants send no referrer (those visits appear as Direct), and
clicks from AI Overviews and AI Mode are counted as Organic Search.
