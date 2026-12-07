# Research & decisions

## My notes: vector and graph RAG {#my-notes-vector-and-graph-rag}

I used the [Meilisearch comparison](https://www.meilisearch.com/blog/graph-rag-vs-vector-rag) to understand the two approaches. I supplied these notes on November 14, 2026; AI organized them and added the technical qualifications below. They are reading notes, not benchmark results.

| Approach | My understanding | Qualification |
| --- | --- | --- |
| Vector | Chunks become numerical embeddings—the “math of meaning.” A similarly embedded question retrieves related passages. | Chunking and embedding are separate steps. Similarity alone does not prove support. |
| Graph | Nodes represent entities and properties; typed edges connect them. A schema and entity resolution can organize related facts. | A graph hop is not automatically semantic similarity. Query embeddings are optional, not required by every graph system. |
| Combined | Retrieve passages and explicit relationships together. | More components need their own evidence and evaluation. |
| Keyword | Retrieve text using matching terms. | A useful inspectable baseline; different wording may miss a match. |

Graph reference: [Neo4j's introduction](https://neo4j.com/docs/getting-started/graph-database/). The clarifications are AI-assisted; independent verification of all technical explanations is not claimed.

## What I learned and decided {#my-takeaways-from-the-technical-research-and-checks}

These are my supplied reflection answers, lightly edited by AI. They explain my decisions rather than claim I independently read every photography source or ran every technical check.

- **Start with vector retrieval.** People may ask the same photography question in different ways. Searching meaning fits the small collection of instructional prose.
- **Reconsider graph retrieval when there is an actual gap.** Connected camera concepts could be modeled, but that alone does not justify a graph. I would reconsider if passage retrieval repeatedly misses evidence needed across connected concepts.
- **Keep the comparison in proportion.** Vector retrieval helped with differently worded questions in the small test; a few straightforward cases and a challenge do not show that it is always better.
- **Keep related context together.** Settings and their conditions should remain retrievable together. That supports the current heading-associated passages without proving they are universally optimal.
- **Check what citations support.** An answer can cite a real passage and still add an unsupported claim. Source support matters more than the existence of an ID.
- **Test unfamiliar questions next.** Compare every new claim, number and qualifier with its cited evidence. This is my proposed extension, not an executed new test.

[Executed retrieval and chunking comparisons](./comparisons) provide the results behind these choices. [Tool alternatives](./tools) explain the implementation selection.

## Representation and import

Chunking divides text into retrievable pieces. Preserve document ID, title, section, URL and stable passage ID. An embedding model represents those pieces numerically; use a compatible model for queries. Token counts require the actual tokenizer, not word counts.

For a graph alternative, define the entities and meaning of each relationship and retain the passage supporting it. An illustrative relation such as a document **cites** another document is a model, not a fact extracted for this app.

Import should check source permission, clean text, deduplicate and retain provenance. Stable IDs make a repeated import update the same records. [The executed source trace](./source-trace) shows the concrete representation; [Checks](./experiments) records the actual repeat-import result.

Further reference: [Weaviate's chunking guide](https://weaviate.io/blog/chunking-strategies-for-rag). Completion of its exercises is not claimed.

<span id="research-comparisons"></span>
<span id="how-content-becomes-evidence"></span>
<span id="vector-graph-and-baseline"></span>
<span id="my-decision-and-reason"></span>
<span id="what-i-compared"></span>
<span id="database-model-and-hosting-comparisons"></span>
<span id="chunking"></span>
<span id="embeddings"></span>
<span id="entities-and-relationships"></span>
<span id="import-and-content-management"></span>
<span id="my-understanding-from-the-reading"></span>
<span id="technical-clarifications-to-my-original-notes"></span>
<span id="what-this-suggests-for-my-photography-project"></span>
<span id="what-i-still-need-to-check"></span>
<span id="further-learning-notes"></span>
<span id="why-vector-retrieval-fits-my-app"></span>
<span id="when-i-would-reconsider-graph-retrieval"></span>
<span id="what-the-retrieval-comparison-tells-me"></span>
<span id="why-i-would-keep-related-content-together"></span>
<span id="what-the-answer-failures-taught-me"></span>
<span id="what-i-want-to-test-next"></span>
<span id="links-between-sources-results-and-my-decisions"></span>

[Earlier detailed notes](https://github.com/mtm5913/RAG-Research/blob/054490377ef073aec9640c11f35ee0b574107262/docs/research.md) are preserved in the dated archive.
