# Voices Returned

[Read the bulletin](https://oppo2357.github.io/voices-returned/) · [poidh #1627](https://poidh.xyz/base/bounty/1627)

An independent good-news feed about people giving books a second life in sound. Hear a recording, thank the reader or volunteer. No tracking, sign-in or audio hosting.

The scheduled workflow checks the [LibriVox RSS feed](https://librivox.org/rss/latest_releases) at 04:17 and 16:17 UTC. refresh.py checks new catalog links for reader credits, runtime, title and language. Publication times come from the feed. Missing records are skipped, failures retain the last deployed edition. Group reads means multiple distinct reader links detected in chapter rows. This is a release bulletin, not a complete catalog or a fact check of the books. Metadata corrections welcome via Issues.

The newest 60 releases are retained. Each has a URL derived from its source link and a dedicated social card. Older links can expire. See LibriVox for source credits and rights in your country.

## Build

Use Python 3.12+, install playwright with pip and run python -m playwright install chromium (Windows uses Edge). Run python refresh.py for new entries, then python covers.py to generate HTML and cards. Serve docs with python -m http.server -d docs. Change base in build.py for other hosts.

Original code and illustration are released under the MIT license. Third-party metadata and linked recordings are excluded.
