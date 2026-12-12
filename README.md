# EU Funding & Tenders Portal: unofficial API reference

A practical, field-tested reference to the **EU Funding & Tenders Portal** data and search APIs (the "SEDIA" back end): the real endpoints, the request shape, the response structure, and the **pitfalls we measured** while tracking Horizon Europe and Erasmus+ calls.

Most write-ups stop at "there is an API". This one is the guide we wish we had had: what to send, what comes back, and where it bites.

> **Not affiliated with, or endorsed by, the European Commission.** No EU emblem is used. Programme names (Horizon Europe, Erasmus+, MSCA) are cited for reference only. Every endpoint and field below was observed on the live portal on the date given; the portal changes without notice, so re-check before relying on any value.

## Who it is for

- International-relations officers and proposal writers who want the raw data behind the portal screen.
- Developers building a funding monitor, a call tracker or a partner-search tool.
- Anyone who called the portal's API and got an opaque JSON blob back.

## What it covers

| Endpoint | Purpose | Doc |
|---|---|---|
| Search API (`/search-api/prod/rest/search`) | Full-text search over topics, calls and organisations | [docs/search-api.md](docs/search-api.md) |
| Facet API (`/search-api/prod/rest/facet`) | Aggregated counts (facets) for filters | [docs/search-api.md](docs/search-api.md#facets) |
| Topic details (`/data/topicDetails/{id}.json`) | Full structured record of one call or topic (**returned 404 on 2026-11-30, see the doc**) | [docs/data-endpoints.md](docs/data-endpoints.md) |
| Partner Search (`/api/partnerSearch/topicOrganisations.json`) | Organisations declared on a topic | [docs/data-endpoints.md](docs/data-endpoints.md) |
| Metadata field dictionary | Which fields each content type returns, and the empty-field traps | [docs/metadata-fields.md](docs/metadata-fields.md) |

Runnable examples (Python standard library only, no dependencies, no personal API key):

- [examples/search_minimal.py](examples/search_minimal.py): a first search, any content.
- [examples/search_calls.py](examples/search_calls.py): filter to **calls and topics** and read the right fields.

## The one thing to know first

The Search API answers a **POST with an empty body**; all parameters go in the **query string**, and the public key is literally `apiKey=SEDIA` (the portal's own front-end key, not a credential). Every value in a result's `metadata` object is an **array**, even when it holds a single value: read `metadata["callIdentifier"][0]`, never `metadata["callIdentifier"]`. That single fact removes most of the confusion.

## Cite this work

Citation metadata is in [CITATION.cff](CITATION.cff) (GitHub shows a "Cite this repository" button). Each release is archived on Zenodo with a DOI.

## Part of a series

This repository opens an open publication series on EU cooperation programmes (Erasmus+, Horizon Europe and related funding streams) by the AAAA Coalition, a network of 60+ institutions, 1,600 academics. The series is non-commercial: nothing is sold from it.

<!-- aaaa-os:bloc pub12-01-reference-api -->
## Prior art and what this adds

Checked on 2026-11-30 with `gh search repos` and the GitHub API. Existing public work on the same portal:

- [CiubotaruBogdan/EU-Funding-Tenders-API](https://github.com/CiubotaruBogdan/EU-Funding-Tenders-API): a Postman collection of the endpoints.
- [ajruben/sedia-api-fetchers](https://github.com/ajruben/sedia-api-fetchers): Python fetchers for the SEDIA search API.
- [pipeworx-io/mcp-eu-funding-tenders](https://github.com/pipeworx-io/mcp-eu-funding-tenders): an MCP server that exposes the portal to AI agents.

They document *how to call* the endpoints. This reference adds what they leave out: the **measured pitfalls** (array-valued metadata, the empty fields on call records, two identifiers that return an empty 200 when mixed up, a data path that answered 404 on the day we tested it), a field dictionary per content type, and dependency-free examples run against the live portal.
<!-- /aaaa-os:bloc pub12-01-reference-api -->

<!-- aaaa-os:bloc pub12-06-guide-terrain -->
## Field guide (December 2026)

[guides/reading-the-portal-through-its-api.md](guides/reading-the-portal-through-its-api.md) explains, in article form, the four traps you meet when you read the portal through its API (an empty request body, array-valued metadata, country and TRL that are not fields, rate limiting that looks like "no results") plus the two-identifier trap, and ends with a six-point checklist before trusting a result.

**Prior art and delta.** Checked on 2026-11-30 with `gh search repos`: [ajruben/sedia-api-fetchers](https://github.com/ajruben/sedia-api-fetchers) and [MichelNivard/eu-grants-feed](https://github.com/MichelNivard/eu-grants-feed) show working code against the same search back end. Neither explains why a correct-looking script returns nothing; this guide is about exactly that, with each trap dated and reproducible.
<!-- /aaaa-os:bloc pub12-06-guide-terrain -->

## Licence

- Code examples (`examples/`): **MIT**.
- Documentation (`docs/`, this README): **CC BY 4.0**.

See [LICENSE](LICENSE). Contributions are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md).
