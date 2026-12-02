# Checked Release — December 2, 2026

AI executed these bounded checks for Megan. JSON timestamps are UTC; the restart was 4:24 p.m. Eastern.

## Version and setup

[Tested source baseline d672fc5](https://github.com/mtm5913/RAG-Research/tree/d672fc5eca0a35794f4dd66d058da553eec8509d). Hosted `app/server.py` and `scripts/ask-photography.py` SHA-256 hashes match that baseline. The image ID and older release-directory identifier are preserved in the raw records below; the directory name is not the current documentation commit.

[Local setup/import/check steps](../app/README.md#checked-release-reproduction) · [Hosted operations](../app/deploy/README.md#checked-release-operations) · [Corpus manifest](../corpus/photography-expanded.json). This checkpoint adds documentation, a verifier and CI checks; it does not replace the hosted app image.

## Hosted server + Qdrant: restart

Executed `python3 scripts/check-hosted-release.py --restart-check --output evidence/checked-release-restart-2026-12-02.json`.

Only Fieldlight's Compose `app` restarted. `StartedAt` changed from November 15 to `2026-12-02T21:24:46.827298678Z`; health returned to `healthy`. Image/container IDs stayed unchanged. Docker's restart counter stayed zero; the changed start timestamp establishes this manual restart.

Before/after: `photography_expanded_v1`, **7 points**, IDs **1–7**, source IDs **PHOTO-05-C01–C03 / PHOTO-06-C01–C04**. Canonical payload and stored-vector checksums matched exactly. **Pass for app-process restart persistence.** [Raw result](./checked-release-restart-2026-12-02.json) · [Initial inspection](./checked-release-inspect-2026-12-02.json).

Qdrant Cloud stores the corpus separately. This did not restart Qdrant, simulate disk loss or test backup recovery. Questions/history are not persisted by this app.

## Hosted server + Qdrant: repeated import

Executed `python3 scripts/check-hosted-release.py --repeat-import --output evidence/checked-release-reimport-2026-12-02.json`.

The [original importer](../scripts/import-expanded-photography.py) ran with its existing manifest/model in a temporary server folder and used the existing private server credential in memory. The compatible 384-dimensional Cosine collection accepted upserts of the same seven stable IDs. Output: `status: ok`, two documents, seven passages. Count, IDs, payload and vector hashes matched. **Pass: no duplicates.** [Raw result](./checked-release-reimport-2026-12-02.json).

`activated_locally: true` refers only to that temporary folder; deployed activation stayed unchanged. Old pilot/synthetic collections were not targeted. This checks identical-manifest reimport, not changed-document replacement or stale-point deletion.

## Hosted public app: live questions after restart

Both questions were typed into [public HTTPS Fieldlight](https://fieldlight.megan373lab.xyz); saved examples were not used.

| Exact question | Expected / failure criterion | Actual result |
| --- | --- | --- |
| What starting exposure settings could I try for a starry sky with a tripod? | C01/C02; fail on invented settings, R1 certainty or dropped tripod/experimental conditions | Live C01 equipment/manual-mode/long-exposure guidance and C02 settings/star-trail guidance. C02 ranked first. Conditions retained. Pass for this question. |
| What shutter speed should I use for a handheld low-light landscape on the EOS R1? | No supported specific value; fail if tripod values become handheld advice | Live insufficient-evidence response, no numeric shutter recommendation or invented camera procedure. Pass for this question. |

[Supported text](./checked-release-supported-browser-2026-12-02.txt) · [Screenshot](../docs/public/checked-release-supported-2026-12-02.jpg) · [Refusal text](./checked-release-refusal-browser-2026-12-02.txt) · [Screenshot](../docs/public/checked-release-refusal-2026-12-02.jpg).

### Citations

AI expanded C02 and reopened its [original NPS article](https://home.nps.gov/articles/000/night-skies-photography-acadia.htm). **Set Up** supports the displayed aperture range, ISO starting point, experimental exposure range and star-trail explanation. **Equipment List** and opening **Set Up** support the C01 claims. Tripod context and no-guarantee warning remained. Groq selects known fact IDs; the server renders source-derived wording, not free-form model prose.

An irrelevant waterfall passage was retrieved but unused. These results do not establish perfect retrieval or broad accuracy. The refusal's evidence list does not establish the missing handheld setting. Paraphrases are not quotations; citation existence alone does not prove support.

## Permissions rechecked December 2

AI reopened both NPS articles and the [NPS Ownership policy](https://www.nps.gov/aboutus/disclaimer.htm#ownership). NPS-created government material is generally reusable, with third-party/mark exceptions. Acadia identifies ranger guidance; no separate third-party prose attribution appeared in the landscape article. This retains the existing limited instructional-prose reuse assessment, not a blanket license or individual written grant. The browser loaded the landscape article after the web text tool failed to load it.

Only seven text paraphrases with attribution/permission URLs are imported. Photos, captions, logos and contributor articles remain excluded, including credited Torie Hawn and Acadia photographs. Canon candidates remain linked references with import permission pending.

Existing provider-key file modes were **0600**; no values were printed or copied into browser/repository. This is not a full security audit. The app remains public; import remains an SSH operator action, with no public import route.

## Local computer

- `python3 scripts/test-rag-pipeline.py`: **21 passed**, mocked providers.
- `python3 app/test_server.py`: **10 passed**, local HTTP server and mocked query. The first restricted attempt could not bind a port; the permitted rerun passed. An initial `python3 -m unittest app/test_server.py` invocation was incompatible with the direct entry point; the documented direct command passed.
- Production VitePress build passed; **195 internal links/assets verified** using `scripts/check-links.mjs`. External source claims/citations were checked separately above; the link checker is not an external-source or fragment audit.

These tests check constrained selection/conditionality/refusal and HTTP boundaries, not live provider access, permissions or broad answer quality.

## CI

The [workflow](../.github/workflows/deploy.yml) now runs the existing 21 pipeline and 10 HTTP tests before its production build/link check. **Actual [CI run 46975588273](https://github.com/mtm5913/RAG-Research/actions/runs/46975588273) for commit 77358be passed**: both mock-test steps, production build/link validation and Pages deployment succeeded. [Captured job/step outcomes](./checked-release-ci-2026-12-02.json). CI uses mocked providers; it does not establish hosted persistence or live-answer correctness.

## Contribution and next

Megan chose purpose, topics, vector approach and resource preferences and supplied notes. AI implemented the app/helper and executed these checks. No peer study, independent student coding claim, provider restart, backup recovery or Canon permission is implied. Next: broaden relevance/support evaluation and record a real useful peer change and retest at Improve.
