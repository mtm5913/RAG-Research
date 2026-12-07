# Tools & hosting

## Chosen stack and alternatives

Choices were researched November 14; the app version last deployed and checked for the evidence-panel change was [e5be09c](https://github.com/mtm5913/RAG-Research/tree/e5be09c). Provider eligibility, pricing and quotas are dated research, not newly verified offers.

| Layer | Selected | Alternatives considered | Reason and tradeoff |
| --- | --- | --- | --- |
| Vector storage | Qdrant Cloud | Self-hosted Qdrant; Chroma on the course server | Keeps the index off a shared, memory-constrained host; adds external availability and quota dependencies |
| Embeddings | Qdrant Cloud inference: `sentence-transformers/all-MiniLM-L6-v2`, 384 dimensions, Cosine | Run MiniLM locally; another hosted embedding API | Avoids local encoder memory/CPU. A different model needs a compatible reindex. |
| Fact selection | Groq `openai/gpt-oss-120b`, strict JSON schema | Gemini API; self-hosted generation | Existing verified provider path; free-tier limits and provider data handling still apply |
| App | Python standard-library HTTP service in a separate course-server container | Earlier FastAPI proposal | Small existing implementation; operational hardening and load capacity remain limited |
| Research site | VitePress on GitHub Pages | Share hosting with the app | Static documentation stays independent of the answer service |

Primary references from that comparison: [Chroma single-node guidance](https://docs.trychroma.com/guides/performance/single-node), [Qdrant deployment](https://qdrant.tech/documentation/quickstart/), [Qdrant Cloud](https://qdrant.tech/documentation/cloud/create-cluster/), [MiniLM model card](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2), [Groq limits](https://console.groq.com/docs/rate-limits), [Groq data handling](https://console.groq.com/docs/your-data), [Gemini pricing/data terms](https://ai.google.dev/gemini-api/docs/pricing).

The goal was no additional service charges, using an already-provisioned host—not a claim that the server/domain are free. Local generation was deferred because acceptable memory/latency on the shared host was not demonstrated. [Original detailed proposals](./archive) preserve the dated option research.

## Actual architecture {#proposed-architecture}

**Owner-side manifest/import → Qdrant vectors + source metadata → question retrieval → Groq fact-ID selection → server validation and checklist rendering → cited/uncited evidence groups.**

The app retrieves four candidates. Project annotations are separated from source-derived evidence. Groq selects allowed IDs; the backend validates them and renders checked wording. The model does not write the displayed checklist prose. Unsupported selections fail closed rather than producing a model-only fallback.

Imports run as owner-side scripts; the public app exposes no import route. Provider keys remain in private server files mounted into the container. Questions and retrieved passages go to the configured providers; no zero-retention guarantee is claimed.

## Resource and hosting constraints

- Existing course server shared with other services; its historical deployment specification described approximately 2 GB RAM / 48 GB disk. This is not a current free-capacity measurement.
- Fieldlight container limits: **192 MB, 0.25 CPU, 64 PIDs**, read-only filesystem and an unprivileged user.
- Requests: **1,000 characters**, one active live request and **three questions per minute globally**. Model selection uses a 2,000-completion-token cap.
- Database/provider inactivity, quota limits and timeouts can make the service unavailable. Qdrant suspension caused an observed failure on December 1; recovery is in the [Build history](./archive).
- No sustained uptime, broader production-hardening or load-test claim is made. Existing hosting and credentials must be supplied separately from a clone.

[Local setup](https://github.com/mtm5913/RAG-Research/blob/main/app/README.md) · [Server setup and scoped operations](https://github.com/mtm5913/RAG-Research/blob/main/app/deploy/README.md) · [Actual release checks](./experiments#release-checks-december-2).

<span id="tools-hosting-resource-comparison"></span>
<span id="constraints-that-drive-the-comparison"></span>
<span id="vector-database-comparison"></span>
<span id="update-cloud-embeddings-verified"></span>
<span id="embedding-comparison"></span>
<span id="free-generation-api-comparison"></span>
<span id="starting-resource-limits-—-proposed-not-measured"></span>
<span id="verification-required-before-selection"></span>
<span id="executed-comparison-supporting-the-current-choice"></span>

[Earlier detailed notes](https://github.com/mtm5913/RAG-Research/blob/054490377ef073aec9640c11f35ee0b574107262/docs/tools.md) are preserved in the dated archive.
