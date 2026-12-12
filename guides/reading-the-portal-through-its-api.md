# Field guide: reading the Funding & Tenders portal through its API

*Version 0.1, December 2026. AAAA Coalition open publication series. Licence: CC BY 4.0.*
*Not affiliated with, or endorsed by, the European Commission. Observations dated 2026-11-30; the portal changes without notice.*

## Why read the portal through its API

The EU Funding & Tenders portal is where Horizon Europe, Erasmus+ (centralised actions) and most other EU programmes publish their calls. The screen is fine for reading one call. It is slow for the questions a grants office actually asks every week: which calls opened since Monday, which ones mention a theme, which organisations have declared interest in a topic, how a deadline moved.

The portal's front end is itself a client of a public JSON API (the "SEDIA" search back end). Calling that API directly answers those questions in seconds. It also has four traps that make a correct script look broken. This guide walks through them in the order you will meet them. The [reference](../README.md) in this repository lists the endpoints and fields; this guide explains how to think about them.

## Trap 1: the request has an empty body

The search endpoint is a `POST`, which suggests a JSON body. It is not one: the body is **empty**, and every parameter goes into the **query string**.

```
POST https://api.tech.ec.europa.eu/search-api/prod/rest/search?apiKey=SEDIA&text=robotics&pageSize=20&pageNumber=1
```

`apiKey=SEDIA` is the key the portal's own web page uses. It is public, the same for everyone, and not a credential. A first script that sends its parameters as a JSON body gets results that ignore the query, which looks like "the search does not work".

What to do: send `data=b""` and build the query string. See [examples/search_minimal.py](../examples/search_minimal.py).

## Trap 2: every metadata value is an array

Each result carries a `metadata` object. Every value in it is a list, even when it holds one value:

```jsonc
"metadata": {
  "callIdentifier": ["HORIZON-CL4-2027-01-01"],
  "caName": ["An example call title"]
}
```

Code that reads `metadata["caName"]` gets a list and prints `['An example call title']`, or fails a string comparison silently. Read the first element through one small helper and use it everywhere:

```python
def first(md, key, default=""):
    v = md.get(key)
    if isinstance(v, list) and v:
        return str(v[0])
    return str(v) if v else default
```

A related trap: on call records, the fields with the obvious names (`identifier`, `title`, `url`) are **often empty**. The real values are in `callIdentifier` and `caName`, and the portal link must be built from the identifier. The [field dictionary](../docs/metadata-fields.md) lists what we observed per content type.

## Trap 3: country and TRL are not fields

It is natural to expect a call record to say which countries are eligible and which Technology Readiness Level is expected. On the records we read, **neither has a reliable field**. Country conditions live in the call's general annexes and conditions text; the expected TRL, when there is one, is written in the topic's "expected outcome" or "scope" prose.

What to do: treat country and TRL as things you *derive* from text and keep the derivation visible (which sentence, which page), rather than a column you read. A filter "TRL 4 calls only" built on a missing field returns nothing and looks like "no calls match".

## Trap 4: rate limiting looks like "no results"

Bursts of requests get throttled. A throttled answer does not always come back as an HTTP error: it can come back as an empty or truncated result set, which a script reads as "nothing found".

What to do: space requests by about 1.2 seconds, retry with a growing pause on any 429 or 5xx, and log the `totalResults` of each page so that a page that suddenly returns zero is visible.

## A bonus trap: two identifiers for one topic

The portal uses two identifiers for the same topic: the readable code in URLs (`HORIZON-…`, `ERASMUS-…`) and a numeric internal id (`ccm2Id`) in some data calls such as partner search. Sending one where the other is expected returns **HTTP 200 with an empty list**, which reads as "no partner has declared interest" rather than "wrong identifier". Keep both identifiers side by side from the start. Details in [docs/data-endpoints.md](../docs/data-endpoints.md).

## A checklist before you trust a result

1. Did you send an empty body and put the parameters in the query string?
2. Do you read every metadata value through `first()`?
3. Do you read `callIdentifier` and `caName`, not `identifier` and `title`?
4. Is any filter on country or TRL derived from text, with its source sentence kept?
5. Are requests spaced, retried, and is `totalResults` logged per page?
6. When a result is empty, did you check the identifier form before concluding "nothing"?

## Limits of this guide

These are observations, not documentation from the portal's owner. They were made on 2026-11-30 against the live API and will drift. If you find one that has changed, please open an issue with the request you sent and what came back: that is how this guide stays true.

## How to cite

AAAA Coalition (2026). *Field guide: reading the Funding & Tenders portal through its API*, version 0.1. https://github.com/AAAA-Coalition/funding-tenders-api-reference
