## 4. Baseline and regressions

Follow `references/running-monitoring.md`, part "Baseline": it defines the fields of a snapshot,
the file format and the severity of each change. Snapshots are saved in `rankmaxxing/baseline/`;
suggest committing them to the repository.

Take a snapshot **before** a release, redesign or migration and another one after it.

The comparison lists changes, worst first:

- `high`: status code is no longer 200, new `noindex`, canonical removed, structured data types
  removed, content now visible only with JavaScript.
- `medium`: changed title, H1, meta description, canonical target, hreflang or final address, a
  Core Web Vital moved to a worse rating.
- `low`: recoveries, additions, a page that was not checked this time.

Before reporting a problem, check that it is real. A new 403, 429 or 503 is often a firewall or
CDN blocking your requests: open the page in a browser or run the `seo-geo-audit` fetch check, and
call it "blocked by the firewall" if visitors get the page. A changed title may be intended: ask.

