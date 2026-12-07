# One source through the app

**Executed November 17, 2026 · response to [issue #2](https://github.com/mtm5913/RAG-Research/issues/2).** This is one bounded source-support example, not a general accuracy claim.

## 1. Original source {#_1-permitted-original-passage-and-location}

[How to Photograph Acadia's Night Skies — NPS](https://home.nps.gov/articles/000/night-skies-photography-acadia.htm), **Set Up**, third suggested-settings bullet:

> Choose a shutter speed from 10 to 20 seconds and experiment with different variations to get the best result.

Its Equipment List includes a sturdy tripod. The recommendation therefore cannot establish a handheld EOS R1 prescription. [Permission assessment](./sources#checked-release-permissions-2026-12-02).

## 2. Stored representation {#_2-representation-and-citation-metadata}

The importer stores a checked paraphrase with the related settings and star-trail context, plus separately labeled project annotations:

```json
{
  "collection": "photography_expanded_v1",
  "point_id": 2,
  "document_id": "PHOTO-05",
  "source_id": "PHOTO-05-C02",
  "section": "Set Up (suggested settings)",
  "url": "https://home.nps.gov/articles/000/night-skies-photography-acadia.htm",
  "accessed": "2026-11-14",
  "synthetic": false
}
```

The pipeline removes project annotations before fact selection. [Full stored text, separated evidence and metadata](./source-trace-2026-11-17.json) · [Embedding/architecture configuration](./tools#proposed-architecture).

## 3. Retrieved passage and answer {#_3-actual-supported-retrieval-and-answer}

**Question:** What starting exposure settings could I try for a starry sky with a tripod?

The live list returned C02 → C01 → PHOTO-06-C02 → C03. C02 was first; the unrelated waterfall passage was retrieved but not used. The displayed checklist cited C02 for experimental exposure settings, kept the tripod context and warned that the range does not guarantee absence of trails. Expanding its citation showed the returned paraphrase and original URL.

**Observed result: pass for this source-support example.** It supports an attributed experiment, not an optimal exposure or guaranteed result. [Actual screenshot](./supported-source-trace-2026-11-17.png).

## 4. Unsupported near-match {#_4-actual-handheld-low-light-evaluation}

The original run also tested a handheld question against nearby tripod evidence and observed a refusal. [Original raw trace](./source-trace-2026-11-17.json) · [Latest same-question evaluation and UI improvement](./experiments#improve-evaluation-2026-12-06).

<span id="executed-source-to-answer-trace"></span>
<span id="changed-checked-next"></span>

[Earlier detailed notes](https://github.com/mtm5913/RAG-Research/blob/054490377ef073aec9640c11f35ee0b574107262/docs/source-trace.md) are preserved in the dated archive.
