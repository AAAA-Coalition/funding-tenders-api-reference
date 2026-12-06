# Data endpoints: topic details and partner search

Besides the search endpoint, the portal exposes plain JSON files for a single topic. These need no key and no POST — a simple `GET`.

## Topic details

```
GET https://ec.europa.eu/info/funding-tenders/opportunities/data/topicDetails/{TOPIC_ID}.json
```

`{TOPIC_ID}` is the call/topic identifier, e.g. `HORIZON-CL5-2026-11-D3-05`. When it resolves, the response is the full structured record behind the "Topic details" screen: title, status, opening and deadline dates, type of action, budget, conditions and the call text.

> **Measured pitfall (2026-11-30):** this exact path returned **HTTP 404** for several current, valid identifiers we tested. The data path has evidently moved or now needs a different id form (possibly the numeric `ccm2Id` rather than the readable code). **Do not assume it works** — until you confirm it against the live portal, get calls through the Search API instead (filter `DATASOURCE = SEDIA_PRD_CENTRICITY`, read `callIdentifier` / `caName`; see [examples/search_calls.py](../examples/search_calls.py)) and build the portal URL from the call identifier.

## Partner search (organisations on a topic)

```
GET https://ec.europa.eu/info/funding-tenders/opportunities/api/partnerSearch/topicOrganisations.json?ccm2Id={CCM2_ID}
```

Returns the organisations that have declared interest in a topic (the portal's "Partner search" tab). `{CCM2_ID}` is the topic's internal numeric id (the `ccm2Id`), **not** the human-readable identifier — you get it from the topic details record or the topic URL.

### Pitfall — two different ids

The portal uses the readable identifier (`HORIZON-…`) in URLs and the numeric `ccm2Id` in the partner-search and some data calls. Keep both; mixing them returns an empty result with a 200 status, which looks like "no partners" rather than "wrong id".

---
*Endpoints taken from production code, 2026-11-30. The portal occasionally changes these paths; re-verify before relying on them.*
