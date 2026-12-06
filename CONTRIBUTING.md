# Contributing

Thanks for helping make this the reference people actually reach for.

## Ground rules

- **Every value carries its source and date.** The portal changes field names and
  paths over time, so each claim should say "observed on YYYY-MM-DD" and, ideally,
  how to re-check it.
- **Measured over guessed.** A documented pitfall ("this path returned 404 on
  2026-11-30") is worth more than an optimistic description. If you can reproduce
  it with a short standard-library script, add it to `examples/`.
- **No credentials, no private data.** `apiKey=SEDIA` is the portal's own public
  key; never add a real API key, token, or any organisation's private data.
- **Examples run with the standard library.** No dependencies unless unavoidable.

## How to propose a change

1. Open an issue describing what you measured (query, endpoint, what came back).
2. For a fix or addition, open a pull request. Keep docs in `docs/`, runnable
   code in `examples/`.
3. Code is MIT, documentation is CC BY 4.0 (see `LICENSE`). By contributing you
   agree your contribution is released under those terms.

## Good first contributions

- Confirm or correct a field name against the live portal.
- Add a worked example for a content type we do not cover yet (news, tenders).
- Report where `topicDetails/{id}.json` works, and with which id form.
