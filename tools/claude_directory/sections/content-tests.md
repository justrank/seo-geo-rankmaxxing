### Testing the receiver

Follow `references/testing-receiver.md`: it lists the requests to send, how to sign them and what
the receiver must answer. It publishes a real, clearly labelled post and deletes it when the
receiver declares `article.delete`. Plain `http` is acceptable only for `localhost`.

The test does not check what only the live site shows: that the returned `url` opens, the post is
in the sitemap and feed, and images and HTML render safely. Check those yourself.

