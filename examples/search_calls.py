#!/usr/bin/env python3
"""
Example 2: find CALLS / TOPICS (not FAQs, not people) in the Search API.

The Search API mixes content types in one result set. You tell them apart with
the DATASOURCE metadata field:

    SEDIA_PRD_CENTRICITY   calls / topics          <-- what we want
    SEDIA_FAQ              frequently asked questions
    SEDIA_PERSON           people
    SEDIA                  mixed (organisations, news, ...)

For a call record, the useful fields are `callIdentifier` and `caName`.
Do NOT use `identifier`, `title` or `url`: on a call record they are often
EMPTY (an empty array, or a topicDetails URL with no id). This trips everyone.

Standard library only; public key apiKey=SEDIA.

Usage:
    python search_calls.py "HORIZON-CL5 climate"
    python search_calls.py "teacher training"
"""
import json
import sys
import urllib.parse
import urllib.request

SEARCH = ("https://api.tech.ec.europa.eu/search-api/prod/rest/search"
          "?apiKey=SEDIA&text=%s&pageSize=%d&pageNumber=1")

CALL_SOURCE = "SEDIA_PRD_CENTRICITY"


def first(md, key, default=""):
    v = md.get(key)
    if isinstance(v, list) and v:
        return str(v[0])
    return str(v) if v else default


def search(query, page_size=50):
    url = SEARCH % (urllib.parse.quote(query[:180]), page_size)
    req = urllib.request.Request(
        url, data=b"",
        headers={"User-Agent": "Mozilla/5.0",
                 "Content-Type": "application/json"},
        method="POST")
    with urllib.request.urlopen(req, timeout=45) as resp:
        return json.loads(resp.read())


def main():
    query = sys.argv[1] if len(sys.argv) > 1 else "HORIZON-CL5 climate"
    data = search(query)
    results = data.get("results") or []
    seen, kept = set(), 0
    print("query: %r  (total matches: %s)\n" % (query, data.get("totalResults", "?")))
    for r in results:
        md = r.get("metadata") or {}
        if first(md, "DATASOURCE") != CALL_SOURCE:
            continue
        call = first(md, "callIdentifier")
        name = first(md, "caName")
        period = first(md, "programmePeriod")
        if call in seen:
            continue
        seen.add(call)
        print("%-28s %s%s" % (call or "(no callIdentifier)", name,
                              ("  [%s]" % period) if period else ""))
        kept += 1
    print("\n%d distinct call(s) on this page (of %d results)." % (kept, len(results)))
    print("Open a call on the portal with:")
    print("  https://ec.europa.eu/info/funding-tenders/opportunities/"
          "portal/screen/opportunities/topic-details/<CALL_IDENTIFIER>")


if __name__ == "__main__":
    main()
