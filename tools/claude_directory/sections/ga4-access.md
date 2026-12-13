## Access

1. Create an access token as in [search-console.md](search-console.md), with the
   `analytics.readonly` scope.
2. Property id: GA4, Admin, Property settings. A number, not the `G-` measurement id
   (`PROPERTY_ID` below).

If a request returns 403 and mentions a quota project, add
`-H "x-goog-user-project: <cloud project id>"`.

No command line: in GA4 open Reports, Acquisition, Traffic acquisition, pick the dimension
"Session default channel group" and compare the two periods.

