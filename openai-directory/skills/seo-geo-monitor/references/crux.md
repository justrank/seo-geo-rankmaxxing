# Core Web Vitals of real visitors

Free, no account. The numbers come from the Chrome UX Report, field data from real Chrome users:
what Google uses for Core Web Vitals. PageSpeed Insights shows them for any public address.

- Request: see `running-monitoring.md`, part "Core Web Vitals".
- In a browser: https://pagespeed.web.dev, enter the address, read "Discover what your real users
  are experiencing". "Origin" there means the whole site.
- No field data means too few real visits. Try the whole site, and use the lab data of the same
  report for the single page.
- Values are the 75th percentile. Each period covers 28 days, so a fix shows fully after 4 weeks.
- For a history compare the snapshots in `rankmaxxing/baseline/`.
