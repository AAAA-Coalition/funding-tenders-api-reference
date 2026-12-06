#!/usr/bin/env python3
"""
Minimal example: query the EU Funding & Tenders Portal Search API (SEDIA).

Standard library only. No dependencies, no API key of your own — `apiKey=SEDIA`
is the public key the portal's own front end uses.

Usage:
    python search_minimal.py "digital education"
    python search_minimal.py "TEL AVIV UNIVERSITY"
"""
import json
import sys
import time
import urllib.parse
import urllib.request

SEARCH = ("https://api.tech.ec.europa.eu/search-api/prod/rest/search"
          "?apiKey=SEDIA&text=%s&pageSize=%d&pageNumber=%d")


def first(md, key, default=""):
    """Every metadata value is an array, even for a single value."""
    v = md.get(key)
    if isinstance(v, list) and v:
        return str(v[0])
    return str(v) if v else default


def search(query, page_size=20, page_number=1):
    url = SEARCH % (urllib.parse.quote(query[:180]), page_size, page_number)
    req = urllib.request.Request(
        url,
        data=b"",                       # POST with an EMPTY body
        headers={
            "User-Agent": "Mozilla/5.0",
            "Content-Type": "application/json",
            # Add these two if you get a 403:
            # "Origin": "https://ec.europa.eu",
            # "Referer": "https://ec.europa.eu/",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        return json.loads(resp.read())


def main():
    query = sys.argv[1] if len(sys.argv) > 1 else "digital education"
    data = search(query)
    results = data.get("results") or []
    print("query: %r  ->  %s result(s) on this page (total: %s)"
          % (query, len(results), data.get("totalResults", "?")))
    for r in results[:10]:
        md = r.get("metadata") or {}
        # Organisation-style fields; a topic/call carries different keys.
        name = first(md, "esIN_name") or first(md, "title")
        country = first(md, "esST_country")
        print(" -", name, ("(%s)" % country) if country else "")
    time.sleep(1.2)   # be polite: space requests ~1.2 s apart


if __name__ == "__main__":
    main()
