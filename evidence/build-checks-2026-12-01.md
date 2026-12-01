# Build checks — December 1, 2026

Scope: existing public Fieldlight app, after resuming the existing Qdrant cluster. AI-executed browser checks at Megan's request; no independent peer test claimed.

## Initial failure and recovery

The typed supported question initially returned “The answer service is temporarily unavailable. No answer was generated.” The existing course-server container was healthy. Read-only provider probes inside the container used existing private mounted credentials without printing/copying them: Groq HTTP 200; Qdrant reset connections at ports 6333 and 443. Megan reported suspension due to inactivity and then resumed the cluster. Repeated browser requests succeeded without app changes or a new import.

## Actual supported question

“What starting exposure settings could I try for a starry sky with a tripod?”

Observed order: PHOTO-05-C02, PHOTO-05-C01, PHOTO-06-C02, PHOTO-05-C03. The checklist cited C02 for experimental settings; retained tripod/manual-mode context and the star-trail warning. C02 expanded its actual paraphrase and original article link. Waterfall passage was retrieved but not selected. Bounded source-support check passed.

- Browser text: [supported capture](./build-supported-browser-2026-12-01.txt)
- Screenshot: [supported result](../docs/public/build-supported-2026-12-01.png)

## Actual unsupported question

“What shutter speed should I use for a handheld low-light landscape on the EOS R1?”

Observed order: PHOTO-05-C02, PHOTO-05-C01, PHOTO-05-C03, PHOTO-06-C02. Answer stated insufficient evidence and did not supply a numeric shutter speed or apply tripod settings to handheld photography. Pass in this run.

- Browser text: [refusal capture](./build-refusal-browser-2026-12-01.txt)
- Screenshot: [refusal result](../docs/public/build-refusal-2026-12-01.png)

These were typed live questions, not saved examples. The record does not capture raw Groq selections or Qdrant scores and does not establish global answer reliability. Existing unit/HTTP tests use fake providers; their execution results are recorded below after running them.

## Local verification completed

- `python3 scripts/test-rag-pipeline.py`: 21 tests passed.
- `python3 app/test_server.py`: initial sandbox denied loopback bind; rerun with local-server permission passed all 10 tests. Mock providers are used by these tests.
- VitePress production build through its installed Node CLI: passed.
- `node scripts/check-links.mjs`: 191 internal file/asset references resolved.
- `git diff --check`: passed.

No claim is made that every external URL or fragment was automatically checked. Public app checks are independent of the mocked local tests. No secrets appear in the committed screenshots, captures, or record.

- Added an explicit Build section ID after discovering the default heading slug differed from the submission fragment. Rebuilt and verified `id="build-review-december-1-2026"` exists in the generated overview HTML. Internal link check still passes (191 references).
