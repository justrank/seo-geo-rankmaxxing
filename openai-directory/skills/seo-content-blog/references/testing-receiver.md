# Testing a receiver

The full rules are in `rest-receiver-v1.md`. Test locally with the throwaway secret below,
never with the real one, and do not ask the user for it. The live address is tested by the user
with **Test and connect** in the JustRank panel.

Do not follow redirects. An HTML answer is a failure. Use `https`, except for `localhost`.

## Signing and sending

```python
import hashlib
import hmac
import json
import secrets
import time
import urllib.error
import urllib.parse
import urllib.request

URL = "http://localhost:8787/articles"
SECRET = "throwaway-secret-for-local-tests"


def send(method, url, body=b"", secret=SECRET, nonce=None):
    timestamp = str(int(time.time()))
    nonce = nonce or secrets.token_hex(16)
    path = urllib.parse.urlsplit(url).path or "/"
    text = "\n".join(["v1", timestamp, nonce, method, path, hashlib.sha256(body).hexdigest()])
    headers = {"Content-Type": "application/json", "X-Signature-Version": "v1",
               "X-Timestamp": timestamp, "X-Nonce": nonce,
               "X-Signature": hmac.new(secret.encode(), text.encode(), hashlib.sha256).hexdigest()}
    request = urllib.request.Request(url, data=body or None, headers=headers, method=method)

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *args, **kwargs):
            return None

    try:
        response = urllib.request.build_opener(NoRedirect).open(request, timeout=20)
    except urllib.error.HTTPError as error:
        response = error
    return response.getcode(), response.read(200_000).decode("utf-8", "replace")
```

## The body

Keys in this order: `envelope_version` "1", `event`, `id` (a UUID), `occurred_at` (ISO, UTC,
seconds), `site` `{"id": "<a UUID v4>", "domain": "example.com"}`, `remote_id` (null for the test and the
first publish), `article` (null for the test). Every id is a UUID sent as text; the receiver stores
it as text, never as a number.

The test article: `id` (a fresh UUID v4, so a receiver with a numeric id column fails the test), `title` "Receiver test article (safe to delete)",
`slug` "justrank-receiver-test", `html` with a link and the Polish sentence "Zażółć gęślą jaźń.",
`excerpt`, `featured_image_url` null, `categories` ["test"], `tags` ["test"], `canonical_url`
null, `published_at`, `status` "publish".

## Sequence and expected answers

| Step | Send | Pass when |
|---|---|---|
| 1 | `connection.test` | 2xx JSON with `supports` including `article.publish` and `article.update`; warn when `article.delete` is missing |
| 2 | the same with a wrong secret | 401 or 403 |
| 3 | the same nonce twice | the second is 401 or 403 |
| 4 | `article.publish` | 2xx with an identifier (`id`, `remote_id`, `post_id`, `data.id` or `data.remote_id`) |
| 5 | the same delivery again (same `id`, new nonce) | no second post |
| 6 | `article.update` with `remote_id` from step 4 | the same identifier |
| 7 | `article.delete` if supported, with `remote_id` and `target` `{id, slug}` | 200 `{"deleted": true}`; 404 or 410 also count as deleted |

Article list, when the site has one: a signed GET of `<list URL>?page=1&per_page=100` (the path is
signed without the query, the body is empty) returns `{"articles": [{"id", "url", "title"}],
"next_page": number or null}` with all three article fields as strings.
