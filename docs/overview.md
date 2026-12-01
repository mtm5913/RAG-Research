# Research index

**2. Individual RAG app + technical research — evolving individual record, updated December 1, 2026.** This notebook is separate from the portfolio research site. Link it under section 2 of the existing combined individual record; it is not an additional submission report.

[Executed passage-to-answer trace and handheld evaluation →](./source-trace)

[Build review — December 1, 2026](#build-review-december-1-2026)

## Start here

| Evidence | Where to find it | Current status |
| --- | --- | --- |
| Working application | [Fieldlight photography assistant](https://fieldlight.megan373lab.xyz) | Hosted prototype; HTTPS, one supported answer, citation expansion and one unsupported-question response checked publicly |
| Vector/graph research and decision | [Research & comparisons](./research.md) | Vector selected provisionally; explicit relationships remain a comparison, not a demonstrated need |
| Sources and permissions | [Sources & tutorials](./sources.md) | Two NPS prose sources represented by seven checked paraphrases; Canon candidates remain permission-pending |
| Exact questions, failures, changes and retests | [Experiments & checks](./experiments.md) | Synthetic and real-source results, three earlier evaluation rounds, constrained checklist and expanded-corpus browser checks |
| Tools and resource tradeoffs | [Tools & hosting](./tools.md) | Qdrant Cloud MiniLM inference, Groq and a separate course-server container |
| Executed retrieval/chunking comparisons | [Comparison results](./comparisons.md) | Live vector vs keyword comparison and local tokenizer/boundary comparison, with raw evidence and limits |
| Outstanding work | [Next steps](./roadmap.md) | Baseline/chunk comparisons, broader evaluation and independent source review remain |

## Purpose and bounded scope

Fieldlight helps photographers explore general night-sky and landscape guidance through typed questions, concise source-backed checklist items and inspectable citations. The intended camera is the Canon EOS R1, but the current permitted corpus does **not** establish R1-specific operations. It must refuse unsupported menu procedures and settings for subjects outside its evidence. Camera connection and photo editing remain future ideas, outside this prototype.

The research site documents learning from the beginning: chunking, embeddings, retrieval, graph relationships, import, tool comparisons and evaluation. The application is a separate product linked from this record.

## Actual foundation

The app uses four-passage vector retrieval from seven indexed passages. Groq selects from checked fact IDs using a strict JSON schema; the backend renders the checklist from allowlisted source-derived wording rather than free-form model prose. This prevents novel model wording in displayed checklist items, but selection relevance, completeness and paraphrase accuracy still require review.

A separate Fieldlight container now runs on the course server behind its existing HTTPS proxy. Credentials stay in private server files; none are included in this record or browser responses. The portfolio and existing deployment repository were not modified. [Read the observed checks and limitations](./experiments.md).

## Changed / checked / next

- **Changed:** Defined a photography purpose; compared approaches and tools; prepared permitted prose; built the local interface and separate hosted foundation; replaced unconstrained answers after observing grounding failures.
- **Checked:** 21 local pipeline tests and 10 HTTP tests; bounded local live browser cases; public HTTPS, supported waterfall answer, citation expansion and R1-procedure refusal. User-reported results are distinguished from AI-executed checks in the record.
- **Next:** Broaden the completed retrieval comparison and run retrieval on alternative chunkings; repeat answer evaluation; independently verify relevant claims and broaden the executed source-support checks. [My explanations of the choices are recorded](./research.md#my-takeaways-from-the-technical-research-and-checks). A working foundation does not complete every research or release requirement.

## Help and contribution

Megan chose the application focus, intended users, initial camera/topics, vector direction and free-option preference; supplied learning resources/notes and privately entered account credentials. AI researched supporting sources, prepared code and paraphrases, reviewed outputs and ran the checks labeled as AI-executed. Those activities are not presented as Megan’s independent reading, peer feedback or authored reflection.


## Peer feedback: homepage readability — November 16, 2026

[GitHub issue #1](https://github.com/mtm5913/RAG-Research/issues/1) records feedback received from a peer and posted by the project owner because the peer could not post directly. The peer reported crowded homepage headline letters/words and process text too small to read: “source → represent → retrieve → answer → check”. The peer was not identified by name in the supplied feedback.

**Decision and changed documentation:** Accept the feedback. Remove negative tracking from the homepage headline and its italic text, add a little word spacing, and use 1.25 line spacing. Increase the process text from 8px desktop / 6px mobile to 14px at both sizes with 1.7 line spacing. Let the card grow and its content flow vertically so wrapped text does not overlap the note. Preserve the wording and site colors. This section records the feedback, decision, change, checks and next step in the existing research record.

**Actual checks:** AI-assisted review of local production builds at 1440 × 1000 and 390 × 844. Both headlines use normal letter spacing; process text computes to 14px. No document-level horizontal overflow was observed (1425px content at a 1440px viewport; 375px at a 390px viewport). The process text wraps on mobile and stays inside its card, below the note. Both headlines and process cards were also visually inspected in Chrome at actual 200% page zoom; content reflowed and the reviewed text remained visible without overlap. Chrome zoom was reset afterward. Production build and internal-link checks passed before adding this review section (154 internal references); final release checks are attached to the issue.

[View the updated desktop homepage screenshot](/peer-review/homepage-desktop.png).

**Help and limits:** AI made the CSS changes, drafted this record and performed the browser/build checks at Megan’s request. The peer supplied the original feedback; these follow-up checks are not a peer retest or a comprehensive accessibility audit. No new employer-source review or RAG answer-quality test is claimed by this visual change.

**Peer follow-up — November 16, 2026:** Megan relayed the peer’s response to the updated homepages: “Yeah that looks much better”. This confirms the peer perceived an improvement after the typography changes. The response did not specify a device, browser, zoom level, or separate test of each text element, so those details are not claimed.

**Decision / next:** Keep the revised typography. Peer confirmation is now recorded; no additional change was requested in this response. Deployment and issue-resolution evidence remains in the linked GitHub issue. Recheck readability if the homepage layout or wording changes.


## Personal source verification — November 17, 2026

Megan checked the app’s night-sky settings against the original Acadia article and confirmed they match. She also noticed an unrelated moving-water passage and confusing source-link labels. [Verification record, decision and planned improvements](./experiments.md#personal-source-verification). This specific personal check is complete; broader research verification is not claimed.

## Build review — December 1, 2026 {#build-review-december-1-2026}

**2. RAG app + technical research**

[Open the hosted Fieldlight app](https://fieldlight.megan373lab.xyz) · [Repository](https://github.com/mtm5913/RAG-Research) · [Import record](https://github.com/mtm5913/RAG-Research/blob/main/evidence/expanded-source-import-2026-11-14.md) · [Source manifest](https://github.com/mtm5913/RAG-Research/blob/main/corpus/photography-expanded.json) · [Completed source-trace issue #2](https://github.com/mtm5913/RAG-Research/issues/2)

### Real question, source, stored piece, retrieval and answer

**Question typed into the public app today:** What starting exposure settings could I try for a starry sky with a tripod?

| Stage | Actual evidence |
|---|---|
| Imported source | [How to Photograph Acadia's Night Skies — National Park Service](https://home.nps.gov/articles/000/night-skies-photography-acadia.htm), **Set Up** suggested-settings bullets. The existing prose-only reuse assessment and exclusions are in [Sources](./sources#photography-source-plan); permission-pending Canon material was not imported. |
| One stored piece | **PHOTO-05-C02**, point ID 2, document PHOTO-05, section **Set Up (suggested settings)**, original article URL and permission URL. The imported text is a checked paraphrase, not a verbatim extraction. [Full chunk, metadata and representation trace](./source-trace#_2-representation-and-citation-metadata). |
| Passage found | The live evidence list returned **PHOTO-05-C02 first**, followed by C01, PHOTO-06-C02, and PHOTO-05-C03. Expanding C02 displayed its actual settings paraphrase and original NPS article link. The unrelated waterfall chunk was retrieved but not used in this answer. |
| Displayed answer | The checklist cited C02 for experimental exposure settings, with equipment/manual-mode context from C01 and a star-trail warning from C02. It preserved the tripod/night-sky limitation and gave no verified EOS R1 recipe. [Actual supported answer screenshot](/build-supported-2026-12-01.png). |
| Model contribution | Qdrant retrieves evidence; Groq selects allowed fact IDs under a JSON schema. The server validates those IDs and renders checked source-derived wording and citations. This is constrained model-selected answer assembly, not free-form model prose. |

[Actual browser text and result record](https://github.com/mtm5913/RAG-Research/blob/main/evidence/build-checks-2026-12-01.md) · [Earlier executed passage-to-answer trace](./source-trace)

### Availability failure, recovery and actual checks

Today's initial supported request failed with **“The answer service is temporarily unavailable. No answer was generated.”** The app container was healthy and a server-side Groq probe returned HTTP 200; Qdrant connections reset. Megan reported the free Qdrant cluster was suspended for inactivity and resumed it. No credentials were copied into this record and no corpus was re-imported.

After the resume, the same typed question returned the supported checklist and expanded C02 evidence above. A second live question—**“What shutter speed should I use for a handheld low-light landscape on the EOS R1?”**—returned an insufficient-evidence response, without a numeric shutter recommendation or transfer of tripod settings to handheld shooting. [Actual refusal screenshot](/build-refusal-2026-12-01.png).

**Observed result:** both bounded live checks passed after recovery. The initial failure remains part of the record. A suspended provider can still make the app unavailable later; check the cluster and rerun a question before presenting it.

### Mocked, unfinished and help received

- These two December browser requests used live Qdrant/Groq calls. The app's **saved-example buttons** replay earlier outputs and are labeled; they were not used for these checks.
- Local pipeline and HTTP tests use mocked provider outputs. They verify boundaries/behavior and are separate from these live answer checks.
- The permitted collection contains two NPS articles represented by seven passages. Canon permissions, broad answer/retrieval quality, and camera-specific coverage remain unfinished. One irrelevant retrieved passage remains an observed limitation.
- Megan chose the focus, audience, topics, vector approach and tool preferences; supplied notes and source checks; and resumed the cluster. AI wrote implementation/documentation and performed the browser and technical checks described here. These are not new peer tests or independent student coding claims.

### Changed / checked / next

**Changed:** Added this Build checkpoint and fresh evidence to the existing individual record. Documented the provider suspension/recovery rather than presenting the November checks as today's result. The hosted application code did not need a change for recovery.

**Checked:** Public HTTPS interface, a new supported question, expanded stored-passage citation, and unsupported handheld refusal on December 1. Local build/test commands and their actual outcomes are in the [check record](https://github.com/mtm5913/RAG-Research/blob/main/evidence/build-checks-2026-12-01.md). Live browser captures contain displayed results, not raw provider logs or vector scores.

**Next:** Broaden source-support and relevance evaluation; improve source-link clarity; continue permission review for Canon candidates. Before Improve, record an actual useful peer change and retest for the required user tasks. No unfinished test is labeled passed.

[1. Portfolio + career research — Build record](https://mtm5913.github.io/Career-Research/plan.html#build-review-december-1-2026)
