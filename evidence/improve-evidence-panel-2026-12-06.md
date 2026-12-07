# Improve: evidence panel — December 6, 2026 (Eastern)

**UI defect resolved and peer co-review/retry completed. Megan clarified December 7 that Daniel checked alongside AI. Browser operation remains attributed to AI; independent solo operation is not claimed.**

## Feedback and its provenance

[RAG issue #3](https://github.com/mtm5913/RAG-Research/issues/3), opened by `dan38-cmyk` at `2026-12-07T02:49:18Z` (December 6 Eastern), reports two live questions and identifies a misleading evidence panel. It says AI operated the test browser at Daniel's request. The initial record therefore left personal participation pending. On December 7 Megan clarified that Daniel checked alongside AI. Together with the posted same-task PASS comment below, this establishes the user-reported peer co-review/retry; it does not recast AI browser operation as Daniel's solo operation.

Before: a correct handheld refusal still displayed four retrieved candidates under “Keep the evidence in sight” without saying they did not answer the question. The supported question also mixed an uncited waterfall passage with its cited night-sky passages.

## Decision and implementation

Accept the issue. [Fix e5be09c](https://github.com/mtm5913/RAG-Research/commit/e5be09c) changes the evidence presentation only:

- Refusals show **No supporting answer found**, explain the evidence gap, and collapse all returned passages inside **Show retrieved candidates — no supported answer**.
- Successful answers show **Passages cited in this answer** separately from a collapsed **Other retrieved candidates — not cited** group. “Cited” describes the answer's references; it is not a new guarantee of factual support.
- Original NPS links, passage details, keyboard access, paraphrase labeling and source-support warnings remain.
- Retrieval, corpus, model, fact-selection rules and displayed answer wording are unchanged. No new camera-specific facts were added to make the unsupported question answerable.

## Exact same-question hosted checks — AI operated

Both questions were typed into [the updated hosted app](https://fieldlight.megan373lab.xyz), not replayed from saved examples. This is an AI verification run after the change, **not Daniel's personal retry**.

| Exact question from issue #3 | Actual post-fix observation |
| --- | --- |
| What shutter speed should I use for a handheld low-light landscape on the EOS R1? | Refusal remains; no numeric shutter recommendation. Four candidates are collapsed by default under an explicit no-supported-answer label. Keyboard Enter expands the group; PHOTO-05-C02, C01, C03 and PHOTO-06-C02 remain inspectable with a warning that they did not answer the question. |
| What starting settings could I try for a starry sky with a tripod? | Live source checklist remains, including tripod/experimental/no-guarantee context. C02, C01 and C03 appear in the cited section; the uncited PHOTO-06-C02 waterfall passage is alone in the other-candidates group. Enter on the C02 citation opens the correct paraphrase and original NPS article link; Enter expands the uncited group. |

[Refusal browser text](./improve-refusal-browser-2026-12-06.txt) · [Expanded candidates](./improve-refusal-expanded-2026-12-06.txt) · [Refusal screenshot](../docs/public/improve-refusal-2026-12-06.jpg) · [Supported browser text](./improve-supported-browser-2026-12-06.txt) · [Expanded uncited group](./improve-supported-expanded-2026-12-06.txt) · [Supported screenshot](../docs/public/improve-supported-2026-12-06.jpg) · [Evaluation summary](./improve-evaluation-2026-12-06.json).

The screenshots were visually inspected at the browser's desktop size. These checks verify grouping and access for two observed results, not a physical-phone test, human comprehension, broader retrieval quality or a comprehensive accessibility audit.

## Local and CI checks

- Local: six new evidence-grouping tests passed (`node --test app/test_evidence.mjs`). They cover a supported answer with an uncited distractor, refusal precedence even if an ID is mentioned, both citation formats, repeated and unknown IDs, missing status and empty retrieval. No provider calls.
- Local: existing 21 pipeline and 10 HTTP checks passed (mock providers).
- [CI run 47739685409](https://github.com/mtm5913/RAG-Research/actions/runs/47739685409) for e5be09c passed, including those test suites and the documentation build/link/deployment workflow. [Captured CI outcomes](./improve-ci-2026-12-06.json).
- Local production documentation build passed; **199 internal links/assets** resolved. The final publication run also validates the updated record. CI is separate from the live checks above.

## Hosted release and setup

App version: [e5be09c](https://github.com/mtm5913/RAG-Research/tree/e5be09c). [Deployment receipt](./improve-deployment-2026-12-06.json) records the old/new image IDs, archive/static hashes and new release `/home/deploy/fieldlight/releases/improve-e5be09c`. Only Fieldlight's app was recreated. It returned healthy; old release/image were retained for rollback. Existing private server credential mounts and the two-document/seven-passage collection configuration were reused. No import, credential rotation, shared-proxy restart or other application restart was performed.

[App/setup instructions](../app/README.md) · [Scoped server operations](../app/deploy/README.md) · [Existing source/permissions record](https://mtm5913.github.io/RAG-Research/sources.html#checked-release-permissions-2026-12-02).

## Submitted same-task recheck — verified December 7

[`dan38-cmyk` recheck comment](https://github.com/mtm5913/RAG-Research/issues/3#issuecomment-7470737343), posted at `2026-12-07T03:23:22Z` (December 6 Eastern), reports **PASS** for the deployed defect fix. Both exact original questions were submitted through the live form. The handheld question still refused unsupported settings and clearly labeled/collapsed four non-supporting candidates. The starry-sky question retained the checklist, separated three cited night-sky passages from one uncited candidate, and its citation opened successfully.

The comment explicitly says AI submitted the live questions and inspected the returned passages/interface at Daniel's request. Megan clarified December 7: “he checked it alongside the ai”. Record the peer walkthrough/retry as completed co-review, with the original AI-operation attribution intact. This does not claim independent solo operation, fresh free-form model prose or comprehensive answer accuracy. Megan authorized closing the resolved UI issue.

## Peer outcome — complete as co-review

The same two tasks were rechecked; the submitted result reports that the unsupported case remains a refusal with clearly separated candidates and that the supported checklist and citation access work. Daniel's participation alongside AI is based on Megan's December 7 clarification, not on an independently observed solo session. Do not invent a device, additional comments or a broader comprehension finding.

No further peer walkthrough is pending for this issue. The reported UI defect can be closed on the strength of the linked same-task recheck and Megan's authorization. AI implemented/deployed the fix and performed this chat's technical checks; Megan supplied the project decisions, feedback link and co-review clarification. Completion of this trace is not a guarantee of a particular rubric score.
