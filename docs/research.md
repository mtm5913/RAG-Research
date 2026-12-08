# Research & sources

## What I learned and decided {#my-takeaways-from-the-technical-research-and-checks}

These are my supplied reflection answers, lightly edited by AI. They explain my decisions rather than claim I independently read every photography source or ran every technical check.

- **Start with vector retrieval.** People may ask the same photography question in different ways. Searching meaning fits the small collection of instructional prose.
- **Reconsider graph retrieval when there is an actual gap.** Connected camera concepts could be modeled, but that alone does not justify a graph. I would reconsider if passage retrieval repeatedly misses evidence needed across connected concepts.
- **Keep the comparison in proportion.** Vector retrieval helped with differently worded questions in the small test; a few straightforward cases and a challenge do not show that it is always better.
- **Keep related context together.** Settings and their conditions should remain retrievable together. That supports the current heading-associated passages without proving they are universally optimal.
- **Check what citations support.** An answer can cite a real passage and still add an unsupported claim. Source support matters more than the existence of an ID.
- **Test unfamiliar questions next.** Compare every new claim, number and qualifier with its cited evidence. This is my proposed extension, not an executed new test.

The comparisons and implementation choices below support these decisions.


::: details Vector, graph and keyword reading notes

<span id="my-notes-vector-and-graph-rag"></span>

I used the [Meilisearch comparison](https://www.meilisearch.com/blog/graph-rag-vs-vector-rag) to understand the two approaches. I supplied these notes on November 14, 2026; AI organized them and added the technical qualifications below. They are reading notes, not benchmark results.

| Approach | My understanding | Qualification |
| --- | --- | --- |
| Vector | Chunks become numerical embeddings—the “math of meaning.” A similarly embedded question retrieves related passages. | Chunking and embedding are separate steps. Similarity alone does not prove support. |
| Graph | Nodes represent entities and properties; typed edges connect them. A schema and entity resolution can organize related facts. | A graph hop is not automatically semantic similarity. Query embeddings are optional, not required by every graph system. |
| Combined | Retrieve passages and explicit relationships together. | More components need their own evidence and evaluation. |
| Keyword | Retrieve text using matching terms. | A useful inspectable baseline; different wording may miss a match. |

Graph reference: [Neo4j's introduction](https://neo4j.com/docs/getting-started/graph-database/). The clarifications are AI-assisted; independent verification of all technical explanations is not claimed.


:::

## Tools and architecture {#tools-hosting}

| Choice | Compared with | Reason / tradeoff |
| --- | --- | --- |
| Qdrant Cloud | Self-hosted Qdrant; Chroma | Keeps the index off the shared server; external availability and quotas apply |
| Cloud MiniLM embeddings, 384 dimensions, Cosine | Local MiniLM; another hosted encoder | Avoids local encoder memory/CPU; a model change requires compatible reindexing |
| Groq `openai/gpt-oss-120b` | Gemini; local generation | Existing verified fact-selection path; provider limits apply, local generation capacity unproven |
| Small Python service on the course server | Earlier FastAPI proposal | Reuses existing hosting; production hardening and load capacity remain limited |

**Flow:** permitted manifest/import → stored passages and vectors → four retrieved candidates → Groq selects fact IDs → server validates and renders checked wording/citations. Groq does not write the displayed checklist prose. A graph would need checked entities, typed relationships and supporting locations; it is not implemented.

Owner import keeps stable IDs and provenance. The public app has no import route. Keys remain server-side; questions/evidence go to providers. Limits: **192 MB, 0.25 CPU, 64 PIDs; 1,000-character questions; one active request; three requests/minute globally.** The goal is no additional service charges, not free hosting/domain. These are the deployed prototype's documented settings, not a load benchmark.

[Setup and current app version](https://github.com/mtm5913/RAG-Research/blob/main/app/README.md) · [Original dated tool comparisons and primary references](https://github.com/mtm5913/RAG-Research/blob/4fd8ddc/docs/tools.md). Provider terms/quotas were researched November 14, not freshly verified offers.

## Sources and permissions {#imported-sources}

The corpus contains **two NPS articles, seven checked text paraphrases**. [Manifest](https://github.com/mtm5913/RAG-Research/blob/main/corpus/photography-expanded.json) · [Import record](https://github.com/mtm5913/RAG-Research/blob/main/evidence/expanded-source-import-2026-11-14.md).

::: details Imported sources, exclusions and permission assessment

| Source | Included sections |
| --- | --- |
| PHOTO-05 · [Acadia night skies](https://home.nps.gov/articles/000/night-skies-photography-acadia.htm), updated October 14, 2021 | Equipment, mode, experimental settings, focus and release; C01–C03 |
| PHOTO-06 · [Beginner's Photography Guide](https://home.nps.gov/articles/photographyguide.htm), updated April 17, 2017 | Composition, waterfall motion, aperture and golden hour; C01–C04 |

<span id="source-permissions"></span>

AI reviewed the prose and [NPS Ownership policy](https://www.nps.gov/aboutus/disclaimer.htm#ownership), most recently December 2. NPS-created government material is generally reusable, with third-party/mark exceptions. Acadia identifies ranger guidance; no separate third-party prose attribution was observed for the landscape text. This is a limited attribution-based assessment, not a blanket license or written individual grant. All photos, captions and logos are excluded.

Canon's [EOS R1 manual](https://cam.start.canon/en/C018/index.html), [landscape](https://www.canon.co.nz/get-inspired/landscape-photography-tips), [low-light](https://www.canon.co.nz/get-inspired/6-low-light-photography-tips) and [exposure](https://www.canon.ca/CanonOutsideOfAuto/learn) guides remain unimported pending permission/edition checks. The [contributor night-sky article](https://home.nps.gov/juba/blogs/dark-sky-photography-tips-and-tricks-for-finding-your-night-sky.htm) is held out because its prose reuse basis was not established. Public access alone is not permission.

Megan checked the night-sky settings against the original article on November 17; [that recorded check](https://github.com/mtm5913/RAG-Research/blob/0544903/docs/experiments.md#personal-source-verification) does not claim independent reading of every source.

:::

::: details Tutorials and learning references

These teach implementation; they are not the answer corpus.

- Course handout: [PDF](/handouts/RAG.pdf) · [HTML](https://kaw393939.github.io/is373-studio/handouts/database-rag-research.html).
- Instructor: [student guide](https://github.com/kaw393939/is373-rag/blob/main/docs/students/index.md), [embeddings](https://github.com/kaw393939/is373-rag/blob/main/docs/students/embeddings.md), [chunking](https://github.com/kaw393939/is373-rag/blob/main/docs/students/chunking.md), [App Studio extension](https://github.com/kaw393939/is373-rag/blob/main/docs/students/from-app-studio.md).
- Technical references: [Meilisearch vector/graph comparison](https://www.meilisearch.com/blog/graph-rag-vs-vector-rag), [Neo4j graph model](https://neo4j.com/docs/getting-started/graph-database/), [Weaviate chunking](https://weaviate.io/blog/chunking-strategies-for-rag).
- Megan's supplied tutorials: [1](https://youtu.be/RxHOiCe2tQo?si=-h05JjLBIj2wJ7zA), [2](https://youtu.be/W-_OBmwrNk4?si=BMGY3ubfXjHdByPR), [3](https://youtu.be/xU8CeMhQt1c?si=si3iAS2teJPkc41V), [4](https://youtu.be/cCD303XsUjI?si=uTdJznzy5v2eN-jL).

The Meilisearch article is vendor-authored; its claims are not project measurements. Tutorial titles/dates/takeaways and handout/exercise completion have not been recorded as finished.

:::

## Measured comparisons {#comparison-results}

::: details Retrieval and chunking results — November 14, AI-executed

Vector and a simple exact-token keyword baseline used the same seven passages and questions. Across six answerable cases, macro recall@4 was **1.000 vector / 0.833 keyword**. One deliberately lexical-mismatched challenge caused the difference; the five straightforward cases tied. This is a small, purpose-selected set, not a general superiority or latency claim. The unsupported R1 procedure was excluded from averages.

The local MiniLM tokenizer/boundary comparison preserved **12/12** declared context units with current heading passages, **8/12** with fixed 64-token windows, and **11/12** with 16-token overlap. Overlap raised stored tokens about 24%. These criteria favor the current checklist's boundaries; alternative chunks were not reindexed or tested for retrieval quality.

**Decision:** retain vector retrieval and the current heading-associated chunks provisionally. Token counts need the actual tokenizer; word counts are not equivalent. Stronger baselines, independent questions and alternate-index tests remain next steps.

[Exact methods, questions and caveats](https://github.com/mtm5913/RAG-Research/blob/4fd8ddc/docs/comparisons.md) · [Retrieval results JSON](/retrieval-comparison.json) · [Chunking results JSON](/chunking-comparison.json) · [Reproduction ZIP](/comparison-reproduction.zip).

:::
