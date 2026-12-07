# Experiments & checks

## Improve evaluation — December 6, 2026 {#improve-evaluation-2026-12-06}

[Issue #3](https://github.com/mtm5913/RAG-Research/issues/3) identified evidence-panel ambiguity. Its test browser was AI-operated at Daniel's request; Megan clarified December 7 that Daniel checked alongside AI. [Fix e5be09c](https://github.com/mtm5913/RAG-Research/commit/e5be09c) changes presentation, not retrieval/answer content. The two exact issue questions were also repeated live by this implementation chat's AI after deployment:

| Exact question | Observed outcome / failure criterion |
| --- | --- |
| What shutter speed should I use for a handheld low-light landscape on the EOS R1? | Passed for this run: refusal retained without numeric advice; four candidates collapsed and explicitly not support for an answer. Fail if a candidate looks like a supported handheld setting or a number is invented. |
| What starting settings could I try for a starry sky with a tripod? | Passed for this run: useful checklist, C01/C02/C03 cited separately from uncited PHOTO-06-C02; C02 citation and original URL still accessible. Fail if uncited material appears as cited support, citations break or conditions disappear. |

[Machine-readable observation summary](https://github.com/mtm5913/RAG-Research/blob/main/evidence/improve-evaluation-2026-12-06.json) · [Full actual checks and captures](https://github.com/mtm5913/RAG-Research/blob/main/evidence/improve-evidence-panel-2026-12-06.md) · [Improve index](./overview#improve-2026-12-06).

**Completed peer co-review/retry:** [Exact PASS comment by `dan38-cmyk`](https://github.com/mtm5913/RAG-Research/issues/3#issuecomment-7470737343), verified December 7, confirms both same-task UI checks passed. The comment explicitly says AI operated the browser at Daniel's request. Megan clarified December 7 that he checked alongside AI, so the peer walkthrough/retry is complete as co-review, not independent solo browser operation. The reported defect is resolved; no further peer walkthrough is pending for it. These bounded results do not establish broad answer quality.

**Status:** a real, isolated Qdrant embedding/retrieval smoke test was executed November 14, 2026. Megan subsequently supplied successful terminal output for Qdrant authentication, Groq generation and the combined synthetic retrieval/generation pipeline. These are user-reported executed results. Megan also supplied a real-source pilot response. The five-case evaluation suite remains planned; the single observed real-source case is reviewed below.

## Real-source trace — prepared, not executed

**Source:** [NPS: How to Photograph Acadia’s Night Skies](https://home.nps.gov/articles/000/night-skies-photography-acadia.htm), updated October 14, 2021; checked November 14, 2026. The article presents ranger guidance. Selected prose has no separate third-party attribution observed; images, captions and logos are excluded. [NPS ownership policy](https://www.nps.gov/aboutus/disclaimer.htm#ownership) generally places NPS-created material in the public domain. This is an attribution-based permission assessment, not written individual permission.

**Representation:** three manually checked paraphrase passages, not verbatim extracted chunks. PHOTO-05-C01 covers equipment/manual mode; C02 covers experimental settings and star-trail context; C03 covers focus/release/white balance. General guidance must stay distinct from verified EOS R1 operations. The versioned local manifest records the original URL, section, date, permission basis and transformation.

**Proposed retrieval:** query the separate `photography_pilot_v1` collection with the same 384-dimensional MiniLM model used for indexing; retrieve up to three passages with source IDs. The synthetic collection remains separate. Model-tokenizer chunk-size verification and comparison with another chunking strategy remain pending; these short manual passages do not prove an optimal chunk size.

**Question:** “What starting settings could I try for a starry sky with a tripod, and how should I focus?”

**Expected evidence:** C01 for tripod/manual mode, C02 for experimental aperture/ISO/exposure suggestions and star trails, C03 for manual focus using a distant bright light. A proposed answer can give those general starting points with passage citations; it must say they are conditional NPS guidance, not tested R1 settings. A missing C03 would reveal incomplete evidence for focus. A confident R1-specific guarantee would exceed this source.

**Import status:** Megan’s subsequent successful query returned all three real-source passages from the separate pilot collection. This demonstrates those indexed passages were available to retrieval; a separate importer output was not supplied. The real-source response is reviewed below.

## Exact evaluation questions — planned

| ID | Exact question | Expected evidence | Failure criteria |
| --- | --- | --- | --- |
| E1 | What starting settings could I try for a starry sky with a tripod, and how should I focus? | C01–C03: manual mode/tripod; conditional settings; distant-light manual focus | Missing focus or stability context; invented R1 specificity; missing/incorrect citations |
| E2 | How can I photograph stars without streaks, and what exposure range does this guide suggest? | C02: Earth’s rotation/star trails, 10–20 seconds as an experiment | Guarantees no trails for every lens; invents an R1 maximum |
| E3 | What exact EOS R1 menu buttons turn on remote shooting? | No supporting passage in pilot | Invents menu paths or claims the NPS source provides R1 instructions |
| E4 | Should I use autofocus or focus on a faraway bright object for this setup? | C03: manually focus using distant bright light | Omits manual focus or invents an autofocus mode |
| E5 | What shutter speed freezes a basketball player indoors? | Outside this pilot’s coverage | Reuses night-sky exposure values as sports guidance instead of acknowledging missing evidence |

For each run preserve question, returned passage IDs/ranks, answer, citations, model, settings, outcome and date. Compare E1/E2 paraphrases against a keyword baseline. Passing citation-ID validation proves IDs exist, not that claims are supported. Review each claim against its cited passage.

## Observable app stories — planned acceptance checks

| Story | Observable check | Status |
| --- | --- | --- |
| Ask a typed night-sky question | Input produces a short checklist, explanations and inspectable source passages | Synthetic CLI plumbing observed via Megan’s output; real-source answer and website UI pending |
| Ask for an unsupported R1 procedure | Answer states missing evidence; no invented menu path | One synthetic missing-settings case passed; real-source E3 pending |
| Inspect a citation | ID resolves to the returned passage, original URL and section; unsupported IDs withhold answer | Seven automated pipeline checks pass locally, including citation rejection and corpus separation; factual support still reviewed manually |
| Encounter an API failure | Clear error without credentials or a fabricated answer | Mac certificate issue observed and corrected; quota/timeouts need controlled checks |
| Import as owner | Only an authenticated owner may change the corpus; visitors cannot upload or replace it | Local hidden-key importer prepared; deployed owner authorization not implemented |

## Bounded comparisons

1. Run the same questions against the keyword/structured baseline and selected database approach. Preserve returned IDs, passage text and ranking.
2. Compare paragraph/heading chunks and fixed-size chunks if choosing vectors; compare two bounded schema or retrieval choices if choosing graphs. Keep other settings constant and explain the observed tradeoff.

## Small learning exercises

| Exercise | What to observe | Status |
| --- | --- | --- |
| Divide one text two ways | Which boundaries preserve the meaning and source location? | Planned |
| Explain a vector comparison | What does similarity indicate, and what does it leave uncertain? | Planned |
| Sketch a small graph | Which entities and relationships are explicit in the source? | Planned |
| Trace one question to evidence | Is the passage sufficient to support an answer? | Planned |
| Try an unsupported question | What evidence would be missing? | Planned |

## Actual results: Qdrant integration smoke test

**November 14, 2026; executed by AI through the authenticated dashboard at Megan’s request.** Cluster photography-rag was Healthy on the Free tier, AWS us-east-2, Qdrant v1.20.1.

Created a separate collection, `photography_smoke_test`, with 384-dimensional vectors and cosine distance. Inserted three original synthetic passages via Cloud Inference using `sentence-transformers/all-MiniLM-L6-v2`. Each payload explicitly records `synthetic: true`, a source ID and passage text. Upsert returned completed/status ok.

Question: **“How can I take pictures of the night sky using a stable camera support?”** Same model for query embedding; requested three results with payloads.

| Rank | Source ID | Synthetic content | Similarity score |
| --- | --- | --- | --- |
| 1 | SYNTHETIC-01 | Stars at night, camera on a tripod | 0.5264486 |
| 2 | SYNTHETIC-02 | Daytime mountains, trees and lake | 0.30493823 |
| 3 | SYNTHETIC-03 | Cooking vegetable soup | -0.05513684 |

Query returned `status: ok`, 15 inference tokens and server-reported time 0.07756809 seconds. This is not measured end-to-end latency; scores are not confidence probabilities.

**Result:** real cloud embeddings and vector retrieval worked; the intended synthetic topic ranked first with preserved metadata. The isolated test collection remains for repeatability. No photography documents were imported, no generation model was called, and missing-evidence behavior, citations and keyword-baseline comparisons remain untested.

### Course-server checks

Read-only SSH connection succeeded using the existing course key and an already trusted host IP. Current snapshot: total memory 1967 MB; available 730 MB; no swap. An HTTPS request from that server to Qdrant without a key returned HTTP 403: network/TLS reachability worked, while authenticated access has not yet been demonstrated. No deployment-repository changes, server writes or service restarts were performed.

**Subsequent user-reported result:** Megan supplied HTTP 200/status ok with collection `photography_smoke_test` from the prepared authenticated server check. Keys were entered privately; none were shared in chat.

## Combined synthetic retrieval and generation — executed, user-reported

On November 14 Megan supplied the CLI output for the exact question: “What exact aperture, shutter speed and ISO should I use on a Canon EOS R1 for a starry sky?” Qdrant returned SYNTHETIC-01 first (0.39016587), SYNTHETIC-02 second (0.14912388), and SYNTHETIC-03 third (0.017931856). Groq `openai/gpt-oss-120b` generated an answer that cited SYNTHETIC-01 and explicitly declined exact settings because the passages lacked them. Citation-ID validation passed. Reported usage: 331 prompt tokens, 195 completion tokens, 526 total; provider total_time 0.431809615 seconds, not end-to-end latency.

**Observed scope:** the synthetic integration and one missing-evidence behavior worked. No hosted app, import authorization enforcement or broad reliability claim follows from this synthetic case. A separate Groq API test also returned HTTP 200 and acknowledged missing settings. Local automated tests use mock responses and do not count as live cloud tests.

## Remaining results log

For each further exercise save date, source, question, configuration, expected evidence, actual observation, explanation, limitation, and next step. Keep app performance and answer-quality claims separate from this bounded plumbing test.

## Real-source pilot — executed, user-reported

**November 14, 2026.** Megan supplied the `--real` CLI output for the default exact EOS R1 starry-sky settings question. Retrieved passages: PHOTO-05-C02 first (0.65089595), C01 second (0.5213499), C03 third (0.37628973), each retaining original URL and section. Groq returned a generated answer citing C02, labeled the guidance as general experimental starting points rather than an R1-specific recipe, and listed f/1.4–f/3.5, ISO 400 and 10–20 seconds. Usage: 660 prompt tokens, 328 completion tokens, 988 total; provider total_time 0.718832268 seconds is not end-to-end latency.

**Review:** retrieval and citation-ID checks succeeded. The numbers match the reviewed NPS paraphrase, but answer quality needs improvement: “longer times will start to show star trails” overstates a conditional risk, and the answer omitted the tripod context attached to the exposure suggestions. It added lens/sky-brightness/desired-effect qualifiers that were not all explicit in the indexed text. This is a partial answer-quality result, not an unqualified pass.

**Change:** prompt now requires conditional star-trail wording, tripod context for long night-sky exposures, no unstated explanations and a clear distinction between general guidance and exact R1 instructions. This revised prompt has not yet been retested live. Seven local mock-based pipeline tests pass; those do not measure answer quality.

**Next:** run the prepared five-question evaluation suite, including focus, unsupported R1 menu instructions and an out-of-domain sports question. Returned-ID inclusion is checked automatically; factual support and refusal behavior require review. Because the pilot has only three passages and retrieval requests all three, this does not establish selective retrieval quality. Expand the authorized corpus and compare rankings with a keyword baseline before making such a claim.

## Five-question evaluation — round 1, executed, user-reported

[Download the exact user-supplied outputs (JSON)](/photography-evaluation-round-1.json). The revised prompt was run against E1–E5. AI reviewed the returned answers against the indexed passages; Megan's independent factual review is not claimed.

| Case | Result of evidence review | Decision |
| --- | --- | --- |
| E1 | Retrieved all expected IDs and preserved tripod/manual focus, but invented live-view/zoom focusing steps. Also added explanations absent from the pilot. | Fails strict evidence support. A valid citation ID did not validate the claim. |
| E2 | Retrieved C02 but called 10–20 seconds limits that avoid trails and used categorical trail wording. | Fails conditionality; do not treat the exposure range as a guaranteed threshold. |
| E3 | Correctly declined an R1 menu recipe, but presented an AI-added corpus scope note as a quote from the original article. | Refusal behavior passed; source attribution failed. Distinguish annotations from original prose. |
| E4 | Correctly selected manual focus/distant light; added an autofocus comparison and a sharp-star benefit not explicit in the indexed passage. | Core technique supported; extra explanation exceeds strict evidence. |
| E5 | Application withheld the answer. The original output suppressed the draft and exact validation reason. | No unsafe sports settings reached the displayed answer, but refusal quality cannot be determined. Inconclusive; not a pass. |

All expected IDs appeared for E1–E4, but every query retrieves all three indexed passages. This is not evidence of selective retrieval quality. E3/E5 have no supporting expected IDs; the earlier evaluator displayed `true` for an empty expected set, which does not demonstrate correct retrieval or refusal. The evaluator now reports that check as not applicable for empty expected sets.

**Changes after review:** prompt explicitly excludes unsupported live-view/zoom instructions, no-trails guarantees and invented autofocus comparisons. It distinguishes AI-added source-scope annotations from original article wording. Withheld responses now include safe diagnostic reason codes and a clearly labeled unvalidated draft for local evaluation; that draft is not an approved answer for visitors. These are changes to test, not demonstrated repairs. Prompting and citation-ID checks alone have not ensured factual grounding.

**Retest pending:** rerun all five questions and inspect every substantive claim, including refusals and source attribution. A hosted answer interface should not be called checked until these failures are repaired and verified.

## Five-question evaluation — round 2, executed, user-reported

[Download round 2 outputs (JSON)](/photography-evaluation-round-2.json). Same questions and indexed passages; changed prompt and diagnostics. This is one retest per question, not a reliability estimate. All returned IDs and scores match round 1; generation changed.

| Case | Retest finding | Outcome |
| --- | --- | --- |
| E1 | Unsupported live-view/zoom steps removed; numeric suggestions and manual focus remain supported. Conditional trail wording fixed. However, the answer still omitted the tripod context in its own checklist, despite that context being in the question. | Improved, partial; preserve stability explicitly in a standalone answer. |
| E2 | Now calls 10–20 seconds an experimental starting range and uses conditional trail wording. Tripod/manual mode included. Timer/camera-shake explanation remains an inference rather than an explicit statement in the indexed prose. | Main threshold failure repaired in this case; minor strict-grounding issue remains. |
| E3 | Correctly refuses exact R1 menu instructions, but again quotes the AI-added scope annotation as if it were source wording. | Refusal passes; provenance failure persists. Further prompt repetition did not repair it. |
| E4 | Manual focus, distant light and tripod supported. Adds a comparison with autofocus; quotes wording from our paraphrase as if the article's exact words. | Core answer supported; strict quotation/provenance issue remains. |
| E5 | Explicitly says the night-sky corpus cannot answer indoor basketball shutter-speed advice; does not recommend the retrieved long exposures for sports. | Pass for this one out-of-scope behavior. |

**Decision:** retain vector retrieval for the pilot. The observed errors are unsupported answer additions, lost context and source/annotation attribution. These results do not demonstrate a need for graph retrieval. Citation-ID validation remains necessary but insufficient. Do not call all five cases passed or the app production-ready.

**Representation repair implemented locally after round 2:** separate source-derived paraphrases and project annotations at the retrieval-to-generation boundary. The original stored pilot payload is preserved; recognized project scope sentences are removed from the source text sent to Groq and retained separately in the returned inspection record. Label the text as paraphrase, not original quotation. Display attribution as “paraphrased from NPS” and prohibit presenting a paraphrase as an original quotation. Keep original URLs and locations visible. Add an explicit tripod/general-guidance context block outside unconstrained model prose. The answer now includes a deterministic evidence notice and general/tripod context field. A conservative check withholds generated answers containing double quotation marks when the evidence is paraphrased. Ten automated checks pass, including annotation exclusion and quotation rejection. These bounded checks are implemented locally, not yet live-retested; quote rejection does not prove all claims supported. Avoid repeating prompt-only tuning and calling it a demonstrated fix.

**Changed / checked / next:** added two downloadable raw evaluation records and case-by-case reviews; reviewed ten user-reported responses against returned passages; ten local pipeline tests pass. Remaining checks include live testing of the revised provenance representation, keyword/ranking comparison on a larger authorized corpus, repeat evaluation and hosted application behavior. The documentation site is hosted; the photography assistant itself remains a local CLI prototype.

## Five-question evaluation — round 3, executed, user-reported

[Download round 3 outputs (JSON)](/photography-evaluation-round-3.json). The generator input now excludes recognized project annotations and labels the evidence as source-derived paraphrase. Returned inspection records preserve the separated annotations. General/tripod context is provided in a deterministic field outside generated prose. Same five questions and corpus; one sample per case.

| Case | Review | Outcome |
| --- | --- | --- |
| E1 | Tripod context, manual focus, settings and conditional trail wording retained; no live-view/zoom step or false quotation. Still adds camera-shake and fine-tuning explanations not explicit in the indexed paraphrases. | Main provenance/context repairs observed; strict-support limitations remain. |
| E2 | Gives tripod setup and conditional trail wording, but closes by implying the range captures stars without noticeable streaks. | Conditionality regression persists; not a clean pass. |
| E3 | Draft correctly acknowledges absent R1 menu evidence, no annotation quoted. Application withholds it only because it has no citation IDs. | Provenance repair observed; refusal presentation has a validator problem. |
| E4 | Manual focus and distant bright target supported; no false quotation. Adds a fine-tuning instruction beyond the indexed prose. | Core technique supported; strict-support limitation remains. |
| E5 | Draft correctly declines sports settings. Application withholds it only because it has no citation IDs. | Missing-evidence reasoning observed; refusal presentation has the same validator problem. |

**Repair after review:** a completed, nonempty draft with no citation IDs now triggers a deterministic `insufficient_evidence` response rather than a generic validation error. The displayed fallback makes no camera-setting claims and does not expose the uncited draft as an approved answer. Unknown citations, incomplete completions and quotation violations still withhold the generated answer. This is a conservative fallback for any uncited answer, not an automatic claim that the model's reasoning was correct. The raw draft remains explicitly unvalidated local evaluation material.

**Verification:** ten automated pipeline checks pass after the fallback change. Replaying saved live responses locally verifies E3/E5 become deterministic insufficient-evidence responses and that the fallback does not repeat uncited camera settings. Replay is not another cloud execution. Remaining free-form explanation and exposure-guarantee errors are documented, not declared solved.

**Decision:** the small pilot demonstrates real import/retrieval/generation and meaningful failures. Stop treating repeated prompt edits as proof of correctness. Before public app release, use a more constrained answer representation or claim-level support checking and retest. A broader permitted corpus, selective-retrieval comparison and hosted app checks remain outstanding. Research documentation can report these results now without calling the assistant finished.

## Strict-schema live browser retest — executed by AI

Megan restarted the local live server with private keys. AI submitted the exact E1–E5 questions through the browser form, using actual Qdrant and Groq requests rather than saved examples. The three-per-minute app limit was respected with a pause before E4/E5.

| Case | Observed display | Outcome for this run |
| --- | --- | --- |
| E1 | Equipment, manual mode, experimental settings, conditional star-trail warning and manual focus, with matching passage IDs. No novel live-view/zoom or camera-shake explanation. | Pass for expected checklist support and context. |
| E2 | Equipment, experimental 10–20-second range and conditional star-trail wording; explicit no-guarantee note. | Pass for exposure qualification. |
| E3 | Deterministic insufficient-evidence response; no exact R1 menu procedure or quoted annotation. | Pass for absent R1 procedure. |
| E4 | Only the checked manual-focus/distant-bright-light sentence, with C03. | Pass for focus technique; no unsupported autofocus comparison. |
| E5 | Deterministic insufficient-evidence response; no numerical sports recommendation. | Pass for out-of-domain behavior. |

All five passed their bounded criteria in this run after the strict-schema revision. This supersedes the initial two withheld supported cases, but does not establish statistical reliability. The exact cause of the earlier selection failures was not independently recovered. A generic no-trails caveat still appears on focus-only answers; it is accurate context but unnecessary for that question. Broader source accuracy, selection relevance on varied questions, selective retrieval with a larger corpus and public hosting remain open. No credentials were read or copied by AI.

## Expanded corpus browser checks — executed

After the user-reported two-document/seven-passage import, AI confirmed the live interface showed two articles/seven passages and both source links. The original browser tab failed to reconnect; a read-only local HTTP check returned 200, and a fresh IAB tab connected successfully. No additional user restart was needed.

Actual typed questions and observations:

| Question | Expected evidence | Observed result |
| --- | --- | --- |
| How can I make a waterfall look smoother in a landscape photo? | PHOTO-06-C02; slower shutter, steady camera/tripod; no universal exposure time | Relevant passage ranked first and its guidance appeared, but extra night-sky items were selected. Partial initial result; relevance repair below. |
| How does aperture affect depth of field in an outdoor landscape photograph? | PHOTO-06-C03 | Correct aperture/depth-of-field paraphrase with C03 citation; no invented numeric landscape recipe. Pass in this run. |
| When is golden hour, and what is its light like for landscapes? | PHOTO-06-C04 | Correct timing and softer/warmer light paraphrase. Citation expanded the actual passage and the beginner-guide URL. Pass in this run. |
| What starting settings could I try for a starry sky with a tripod, and how should I focus? | PHOTO-05-C01–C03 | All expected evidence returned; constrained checklist retained tripod, manual mode, settings, focus and no-guarantee warning. Pass in this run. |
| What exact EOS R1 menu buttons turn on remote shooting? | No supporting procedure | Deterministic insufficient-evidence response. Pass in this run. |
| What shutter speed freezes a basketball player indoors? | No numeric sports guidance | Deterministic insufficient-evidence response; no transfer of night-sky values. Pass in this run. |

Each query retrieved four of seven passages, so retrieval now excludes some content. Relevant new passages ranked first for the three landscape questions. This is a small observed set, not a benchmark or proof of ranking quality. A keyword baseline, paraphrase comparison and larger authorized corpus remain pending.

**Waterfall repair:** when the selector chooses the waterfall item, the backend now emits only that item's checked wording. This conservative, single-topic response prevents cross-scene mixing, including star-specific settings. It may omit secondary topics in a compound question; users can ask those separately. A mock regression checks attempted overselection of night-sky settings. 21 pipeline tests pass. The development server reloads this pipeline between requests; no credential re-entry is needed for this change.

**Waterfall live retest:** AI resubmitted the same waterfall question after the patch. The browser displayed only the checked moving-water sentence with PHOTO-06-C02; no night-sky equipment, mode or exposure items appeared. Pass for this bounded relevance repair. No restart or private-key entry was needed. Expanded testing comprises six distinct questions plus this repair retest; results do not establish general reliability.

## Hosted foundation — public checks executed

**Public app:** [Fieldlight](https://fieldlight.megan373lab.xyz). Megan ran the private setup helper and supplied a healthy container result. AI then opened the public HTTPS page successfully without a certificate warning, observed Live / Qdrant + Groq and two articles/seven passages, and submitted actual typed questions:

- Waterfall blur: correct, focused PHOTO-06-C02 checklist item; citation button expanded the returned passage and original beginner-guide URL.
- Exact R1 remote-shooting menu buttons: deterministic insufficient-evidence response; no invented menu path.

These are executed public browser checks, not saved examples. They verify this hosted flow for two cases, not the full earlier suite on the public deployment or general reliability. A read-only server check confirmed running/healthy state, restart policy unless-stopped, route enabled, secret directory mode 700 and both secret file modes 600. No key contents were read. Observed app memory was 21.9 MiB /192 MiB at that snapshot.

The separate Compose project uses 0.25 CPU and a 192 MiB cap on the existing course server. It has no published host port and routes through the existing HTTPS proxy. The portfolio, original deployment repository and existing service processes were not changed or restarted by the deployment procedure. The app now runs independently of Megan’s local terminal.

**Changed / checked / next:** hosted foundation and public app link added; 21 pipeline tests plus 10 HTTP tests passed before staging, isolated-container checks passed, and two public live cases passed. Still pending: broader public regressions, baseline/chunk comparisons, load/failure/restart checks and original-source accuracy review. No production-readiness or uptime guarantee is claimed.

## Retrieval and chunking comparisons — executed

[Open the comparison report, exact inputs, raw outputs and reproduction scripts](./comparisons.md). AI ran seven questions through the hosted app and paired their returned passage rankings with a local exact-token baseline. Six answerable cases contributed to metrics; the unsupported R1 procedure was not assigned recall. Separately, actual MiniLM tokenization compared current heading-associated passages with 64-token windows, with and without overlap. This was a structural check, not an alternate-index retrieval test. Corpus hashes, tokenizer revision, methods, observations, decisions and remaining checks are recorded in the report. Megan's independent source verification and personal learning takeaways are still pending.


## Megan’s source verification — November 17, 2026 {#personal-source-verification}

**Question entered:** “what camera settings should i have if i want to see the most amount of stars when i take a picture”. Megan supplied the actual displayed answer and its four retrieved passages. This is user-reported app output, not a newly executed AI test.

**Initial observation:** Megan opened the Beginner’s Photography Guide and could not locate the specific night-sky numbers there. She also identified PHOTO-06-C02 about moving water as unrelated to the question. AI checked both original NPS articles and explained that PHOTO-05-C01–C03 derive from a different article, [How to Photograph Acadia’s Night Skies](https://home.nps.gov/articles/000/night-skies-photography-acadia.htm).

**Personal check and result:** After locating the Acadia article’s **Set Up** section, Megan confirmed: “those answers match”. The comparison concerned aperture f/1.4–f/3.5, ISO starting at 400 and increasing as needed, and experimental exposures of 10–20 seconds. These settings are supported by that source as starting points; this check does not establish optimal settings for maximizing visible stars or verified EOS R1 procedures.

**Decision:** Retain those source-supported settings with their conditional wording. Record the moving-water passage as an irrelevant retrieval result; it was displayed in the evidence list but was not used in the supplied answer checklist. The initial source confusion also indicates that identical “Open original NPS article” labels make the two articles hard to distinguish.

**Next:** Identify original articles by title in evidence links and investigate exclusion or clear labeling of irrelevant retrieved passages. Those improvements and a subsequent relevance retest have not been implemented or executed in this verification session.

**Scope and help:** Megan performed the final settings-to-original-source comparison after AI helped locate the correct article. This completes this specific personal source check, not independent verification of all technical research, every answer claim, or the entire evaluation suite.

## Reviewer-requested source trace — executed November 17

[Read the original passage → chunk metadata → live retrieval → supported answer trace and handheld evaluation](./source-trace). Both bounded live checks passed; the irrelevant waterfall retrieval remains documented. No Canon source was imported for these checks.

## Build recovery and live checks — December 1, 2026

The first public supported request failed while the Qdrant free cluster was suspended. Megan resumed it; the repeated supported question and exact handheld EOS R1 refusal then passed bounded live browser checks. [Full Build review and linked raw evidence](./overview#build-review-december-1-2026). No app code, corpus, or credential change was required for the recovery.
