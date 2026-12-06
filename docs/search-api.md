# The Search API (SEDIA)

The portal's search box is backed by a single JSON endpoint. It is public and needs no account.

## Endpoint

```
POST https://api.tech.ec.europa.eu/search-api/prod/rest/search?apiKey=SEDIA&text=<query>&pageSize=20&pageNumber=1
```

- **Method:** `POST` with an **empty body** (`data=b""`). The parameters live in the query string, not in the body.
- **`apiKey=SEDIA`** is the public key the portal's own front end uses. It is not a secret and not yours; do not treat it as a credential.
- **`text`** is the URL-encoded query (free text, e.g. an organisation name or a topic keyword). Keep it short; we cap ours at ~180 characters.
- **`pageSize`** (max 100 in practice) and **`pageNumber`** (1-based) page the results.

### Headers that matter

```
Content-Type: application/json
User-Agent: Mozilla/5.0
```

Some deployments also expect `Origin: https://ec.europa.eu` and `Referer: https://ec.europa.eu/`. Add them if you get a 403.

## Response shape

```jsonc
{
  "totalResults": 1234,
  "results": [
    {
      "reference": "...",
      "url": "https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/...",
      "metadata": {
        "esIN_name":    ["EXAMPLE UNIVERSITY"],   // note: ARRAYS, even for one value
        "esST_country": ["XX"],
        "esIN_city":    ["EXAMPLE CITY"],
        "esIN_pic":     ["999999999"]
      }
    }
  ]
}
```

### Pitfall #1 — every metadata value is an array

The single most common mistake. Read the first element:

```python
def first(md, key, default=""):
    v = md.get(key)
    if isinstance(v, list) and v:
        return str(v[0])
    return str(v) if v else default
```

### Pitfall #2 — the content type decides the field names

An **organisation** result carries `esIN_name`, `esIN_pic`, `esST_country`, `esIN_city`.
A **topic / call** result carries different keys (identifier, title, deadline, status, programme). When in doubt, print `sorted(result["metadata"].keys())` for one result before mapping fields — the portal changes them over time.

### Pitfall #3 — country and TRL are not always present

In our own extracted call database, **country and TRL have no reliable column**: they are absent from many topic records and must be derived from the topic text or the call conditions, not read as a field. Do not assume every call exposes a country or a Technology Readiness Level.

### Pitfall #4 — rate limiting

Space requests by **~1.2 s**. Bursts get throttled, and a throttled response can look like "no results" rather than an error.

## <a name="facets"></a>The Facet API

Same host, for aggregated counts (how many open calls per programme, per type of action, etc.):

```
POST https://api.tech.ec.europa.eu/search-api/prod/rest/facet?apiKey=SEDIA
```

Use it to build filter counts without pulling every result. The request body carries the query and the facet fields you want aggregated.

---
*Field names and the empty-POST shape were taken from production code, verified 2026-11-30. Re-check against the live portal before relying on any specific key.*
