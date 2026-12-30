# GA4: organic and AI traffic

Free. The user needs at least the Viewer role on the GA4 property. They open the reports in their
own browser and attach the export or read out the numbers.

## Sessions by channel

1. Reports, Acquisition, Traffic acquisition.
2. Dimension "Session default channel group", last 28 days compared with the period before.
3. Share this report, Download file, CSV.

The channels `Organic Search` and `AI Assistant` are the two that matter here: sessions and key
events.

## Which assistants send visits, and to which pages

Also catches AI referrals that are not in the `AI Assistant` channel.

1. Explore, Blank. Dimensions "Session source" and "Landing page", metric "Sessions".
2. Filter: "Session source" matches regex
   `.*(chatgpt|openai|perplexity|gemini|copilot|claude|deepseek|grok|mistral).*`
3. Export as CSV.

Both numbers undercount: many assistants send no referrer (those visits appear as Direct), and
clicks from AI Overviews and AI Mode are counted as Organic Search.
