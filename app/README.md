# Fieldlight browser prototype

Separate from the VitePress research site. Python standard library only; no install needed.

**December 6 evidence-panel release:** [e5be09c](https://github.com/mtm5913/RAG-Research/tree/e5be09c) is deployed at the same Fieldlight URL. Cited passages are separated from uncited candidates; refusals collapse candidates and label the missing support. [Actual issue/fix/AI retest and pending personal retry](../evidence/improve-evidence-panel-2026-12-06.md). Run `node --test app/test_evidence.mjs` on Node 24 for the six no-provider grouping regressions, alongside the existing Python checks. This is an interface change, not a new corpus/model or broader accuracy claim.

**Current hosted prototype:** https://fieldlight.megan373lab.xyz . Local startup instructions below remain useful; historical statements about pending deployment/strict-mode checks are superseded by the dated [December 2 Checked Release evidence](../evidence/checked-release-2026-12-02.md).

## Checked Release reproduction

1. Check out the [tested source baseline](https://github.com/mtm5913/RAG-Research/tree/d672fc5eca0a35794f4dd66d058da553eec8509d), or inspect the current checkpoint's changes separately. Use Python 3.13 for the app; no third-party Python packages are required.
2. For a fresh permitted corpus, run `python3 scripts/import-expanded-photography.py` from the repository root and enter the existing Qdrant key privately. It upserts seven stable IDs from `corpus/photography-expanded.json` using MiniLM-L6-v2 cloud inference, 384 dimensions and Cosine distance. A compatible Qdrant cluster with inference enabled is required. Review source permissions before importing any new document. No provider key belongs in GitHub or a browser form.
3. Run `python3 app/server.py --live`, enter Qdrant/Groq keys privately and open `http://127.0.0.1:8765`. Groq must support the configured `openai/gpt-oss-120b` strict schema. Credentials stay in this process's memory. For offline saved-example preview, omit `--live`; that is not live QA.
4. Ask the supported tripod starry-sky question and unsupported handheld EOS R1 question from the [actual check record](../evidence/checked-release-2026-12-02.md). Expand each citation and compare it with the original, including conditions. Do not mark your own rerun passed until you observe it.
5. For local mock checks run `python3 scripts/test-rag-pipeline.py` and `python3 app/test_server.py`. For the documentation site use Node 24, pnpm 11.25.0, `pnpm install --frozen-lockfile` and `pnpm run check`.
6. Existing course-server operators can follow the [scoped hosted verification steps](./deploy/README.md#checked-release-operations). A new deployment needs the DNS, private credential files and proxy prerequisites below; cloning the repo does not provide provider accounts, keys or course-server access.

## Start

From the RAG-Research folder:

```sh
python3 app/server.py
```

Open http://127.0.0.1:8765 for a saved-example preview. Saved examples are exact prior live test results, visibly labeled, with known limitations. Typed questions require live mode.

```sh
python3 app/server.py --live
```

Enter the existing Qdrant key, then Groq key privately. They stay in process memory; neither browser nor files receive them. Environment variables `QDRANT_API_KEY` and `GROQ_API_KEY` are also supported. Keep terminal open; Ctrl+C stops the app. Never put keys in a URL or source file. Default backend targets the existing NPS pilot collection; no import, upload or delete route exists.

## Boundaries

The server binds only to loopback, validates host/origin and a per-process request token, accepts bounded questions, allows one live request at a time and three per minute, and strips diagnostic drafts and project notes from browser responses. It sets a restrictive Content Security Policy. Model text is rendered as text with a small allowlist for formatting and citation buttons. Questions and request logs are not saved by this app. Provider data handling still applies to live requests.

General/tripod context and prototype limits always accompany answers. Citation buttons expand the actual returned passage with its original NPS URL. These are AI-prepared paraphrases, not original quotations. Unsupported additions and conditionality errors remain documented; citation-ID checks do not prove factual support. Saved-example answers retain their original flaws and are labeled accordingly.

This is a local browser prototype, not a public production deployment. Server secrets, TLS proxy configuration, deployed access control, process management and resource checks must be configured and verified in a separate app deployment. The original course deployment repo has not been modified. Do not expose this loopback development server publicly.

## Constrained checklist revision

Live NPS answers now use `source_checklist_v1`: Groq selects only an answerable flag and known fact IDs in JSON. The backend verifies IDs against exact allowlisted sentences present in retrieved passages with the expected original URL. It renders the checklist itself; generated wording cannot reach the answer. Exposure selections require equipment and conditional star-trail context. Invalid selections fail closed; insufficient support gets a fixed refusal. This prevents novel model prose in displayed checklists; it does not prove semantic relevance or correctness of the original paraphrases. Saved examples still replay the earlier free-form version and remain labeled.

Restart an already-running server after code changes (Ctrl+C, then the same `--live` command); credentials must be entered again. No existing process or credential file is changed automatically.

### Development diagnostics

The local live server reloads the developer-owned pipeline module between requests, preserving credentials only in its private process closure. Changes to the web server itself still need a restart. Safe validation reason codes may be returned in API responses, but raw model drafts remain excluded. Checklist selection now uses Groq strict JSON Schema with enumerated fact IDs; backend validation remains in place. The initial JSON-object live revision withheld two supported answers; the exact original validation reason was not exposed, so that failure was not fully diagnosed. The stricter revision must be tested live before success is claimed.
