# Checks & improvements

## Peer issue → fix → retry {#improve-evaluation-2026-12-06}

[Issue #3](https://github.com/mtm5913/RAG-Research/issues/3) reported that retrieved passages looked like supporting evidence even when the app refused an answer. The successful case also mixed cited material with an uncited waterfall passage.

**Fix:** [e5be09c](https://github.com/mtm5913/RAG-Research/commit/e5be09c) separates cited passages from collapsed uncited candidates and explicitly labels refusal candidates as insufficient to answer. Retrieval and answer content were unchanged.

| Exact repeated question | Post-fix observation / failure criterion |
| --- | --- |
| What shutter speed should I use for a handheld low-light landscape on the EOS R1? | Refusal retained; four candidates collapsed and labeled non-supporting. Fail on invented settings or candidates presented as support. [Screenshot](/improve-refusal-2026-12-06.jpg). |
| What starting settings could I try for a starry sky with a tripod? | Checklist retained; three cited night-sky passages separated from one uncited waterfall candidate. Citation opened the correct source. Fail if conditions disappear, citations break or uncited material is presented as cited. [Screenshot](/improve-supported-2026-12-06.jpg). |

[Daniel's same-task PASS comment](https://github.com/mtm5913/RAG-Research/issues/3#issuecomment-7470737343) confirms the fix. The issue is closed. His peer co-review alongside AI was clarified by Megan on December 7; [contribution attribution](./overview#contribution-and-help) records the distinction.

[Detailed record and raw captures](https://github.com/mtm5913/RAG-Research/blob/main/evidence/improve-evidence-panel-2026-12-06.md) · [Evaluation JSON](https://github.com/mtm5913/RAG-Research/blob/main/evidence/improve-evaluation-2026-12-06.json) · [Deployment receipt](https://github.com/mtm5913/RAG-Research/blob/main/evidence/improve-deployment-2026-12-06.json).

## Source-to-answer example {#source-trace}

::: details One original passage through storage, retrieval and answer

**Executed November 17.** Original: [NPS Acadia night skies](https://home.nps.gov/articles/000/night-skies-photography-acadia.htm), **Set Up**, third settings bullet:

> Choose a shutter speed from 10 to 20 seconds and experiment with different variations to get the best result.

The Equipment List includes a tripod. The stored paraphrase **PHOTO-05-C02** (point 2, document PHOTO-05, section *Set Up — suggested settings*) retains settings and star-trail context with the original URL. Project annotations are separated before selection. [Full stored text/metadata and trace](./source-trace-2026-11-17.json).

**Question:** What starting exposure settings could I try for a starry sky with a tripod?

C02 ranked first. The checklist cited it, treated the range as experimental, kept tripod context and warned that it did not guarantee trail-free stars. Expanding C02 showed the paraphrase and original URL. An unrelated waterfall candidate was retrieved but unused. **Pass for that bounded source-support check**, not proof of optimal exposure or general accuracy. [Actual screenshot](./supported-source-trace-2026-11-17.png).

:::

## Release checks — December 2 {#release-checks-december-2}

| Environment | Executed check | Result |
| --- | --- | --- |
| Hosted app + Qdrant | Restart only Fieldlight; compare stored IDs, payload and vector hashes | Seven points unchanged; app healthy. [Raw restart record](https://github.com/mtm5913/RAG-Research/blob/main/evidence/checked-release-restart-2026-12-02.json) |
| Hosted app + Qdrant | Repeat the same manifest import | Seven stable IDs, identical hashes, no duplicates. [Raw import record](https://github.com/mtm5913/RAG-Research/blob/main/evidence/checked-release-reimport-2026-12-02.json) |
| Hosted HTTPS interface | Supported/unsupported questions and expanded citation | Passed those bounded cases. [Dated release record](https://github.com/mtm5913/RAG-Research/blob/main/evidence/checked-release-2026-12-02.md) |

This was app-process persistence, not a Qdrant restart or backup restore. Reimport covered the identical manifest, not changed-document deletion.

## Automated checks

The December 6 app fix passed **21 pipeline, 10 HTTP and 6 evidence-grouping tests** locally and in [CI run 47739685409](https://github.com/mtm5913/RAG-Research/actions/runs/47739685409). These use mocked providers or no providers; they do not establish live-answer accuracy. Documentation build/link validation is also in the [publication workflow](https://github.com/mtm5913/RAG-Research/actions).

The two live UI runs above are separate from CI. Saved-example buttons replay labeled older outputs and are not live tests.

## Comparison evidence

[Measured comparison results and raw evidence](./research#comparison-results).

## Remaining checks

Broader relevance, ambiguous/compound questions, stronger baselines, alternative indexes and load/failure behavior need more evidence. These observed results do not establish general reliability.

[Older failures, repairs and checkpoint records](https://github.com/mtm5913/RAG-Research/blob/0544903/docs/experiments.md).

<span id="experiments-checks"></span>
<span id="real-source-trace-—-prepared-not-executed"></span>
<span id="exact-evaluation-questions-—-planned"></span>
<span id="observable-app-stories-—-planned-acceptance-checks"></span>
<span id="bounded-comparisons"></span>
<span id="small-learning-exercises"></span>
<span id="actual-results-qdrant-integration-smoke-test"></span>
<span id="course-server-checks"></span>
<span id="combined-synthetic-retrieval-and-generation-—-executed-user-reported"></span>
<span id="remaining-results-log"></span>
<span id="real-source-pilot-—-executed-user-reported"></span>
<span id="five-question-evaluation-—-round-1-executed-user-reported"></span>
<span id="five-question-evaluation-—-round-2-executed-user-reported"></span>
<span id="five-question-evaluation-—-round-3-executed-user-reported"></span>
<span id="strict-schema-live-browser-retest-—-executed-by-ai"></span>
<span id="expanded-corpus-browser-checks-—-executed"></span>
<span id="hosted-foundation-—-public-checks-executed"></span>
<span id="retrieval-and-chunking-comparisons-—-executed"></span>
<span id="personal-source-verification"></span>
<span id="reviewer-requested-source-trace-—-executed-november-17"></span>
<span id="build-recovery-and-live-checks-—-december-1-2026"></span>

[Earlier detailed notes](https://github.com/mtm5913/RAG-Research/blob/054490377ef073aec9640c11f35ee0b574107262/docs/experiments.md) are preserved in the dated archive.
