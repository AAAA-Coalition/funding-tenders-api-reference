# Metadata field dictionary (Search API)

The Search API returns mixed content in one result set. Each result has a
`metadata` object whose keys depend on the **content type**. This page lists the
fields we have actually observed (2026-11-30), grouped by content type. Values
are always arrays — read `[0]`.

## Telling content types apart

Use `DATASOURCE` (and, as a cross-check, the numeric `type`):

| DATASOURCE | What it is | `type` seen | Key fields |
|---|---|---|---|
| `SEDIA_PRD_CENTRICITY` | **Calls / topics** | `6` | `callIdentifier`, `caName`, `programmePeriod`, `frameworkProgramme`, `startDate` |
| `SEDIA_FAQ` | FAQ entries | `3` | `esIN_keyword` (the topic the FAQ refers to), `esST_question`, `esST_answer` |
| `SEDIA_PERSON` | People | — | person fields |
| `SEDIA` | Organisations, news, misc. | varies | `esIN_name`, `esIN_pic`, `esST_country`, `esIN_city` (organisations) |

## Call / topic record (`SEDIA_PRD_CENTRICITY`)

| Field | Meaning | Note |
|---|---|---|
| `callIdentifier` | The call code, e.g. `HORIZON-CL5-2023-D3-01` | **Use this** as the id |
| `caName` | Call name / title | Human-readable |
| `programmePeriod` | e.g. `2021 - 2027` | |
| `frameworkProgramme` | A numeric programme code (e.g. `43108390`) | Code only, no label exposed |
| `startDate` | ISO datetime | |
| `keywords` | HTML snippet with call text (incl. "closed on …") | Strip HTML |
| `identifier` | **Often empty `[]`** | Do not rely on it |
| `title` | **Often empty `[]`** | Use `caName` instead |
| `url` | **Often a topicDetails URL with no id** | Do not rely on it — build the portal URL yourself |

### Pitfall — the "obvious" fields are the empty ones

On a call record, `identifier`, `title` and `url` are frequently empty, while the
real values live in `callIdentifier` and `caName`. Code that reads `title`/`url`
silently gets nothing and looks like "no results".

### Building a portal link for a call

There is no usable `url` on the record. Construct it from `callIdentifier`:

```
https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/topic-details/<CALL_IDENTIFIER>
```

## Organisation record (`SEDIA`)

| Field | Meaning |
|---|---|
| `esIN_name` | Organisation name |
| `esIN_pic` | PIC (participant identification code) |
| `esST_country` | Country code (`IL`, `PL`, …) |
| `esIN_city` | City |

### Pitfall — organisationType is a bare code

Where present, `organisationType` is a bare numeric code (e.g. `310790xx`) with
**no label anywhere** in the response. None of the codes are documented in the
payload; treat them as opaque unless you have your own mapping.

---
*Observed from the live API on 2026-11-30. The portal changes field names over
time; print `sorted(result["metadata"].keys())` on a fresh result before trusting any key.*
