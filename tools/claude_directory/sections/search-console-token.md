## 2. Token

The user creates it in the browser, in Google's OAuth 2.0 Playground
(https://developers.google.com/oauthplayground):

1. Step 1, "Input your own scopes": `https://www.googleapis.com/auth/webmasters.readonly`, and for
   GA4 also `https://www.googleapis.com/auth/analytics.readonly`. Authorize with the Google account
   that has access to the property.
2. Step 2, "Exchange authorization code for tokens".
3. Give the access token to the agent. It takes the place of `YOUR_ACCESS_TOKEN` in requests.

The token lasts about an hour: create a new one when you get HTTP 401.

