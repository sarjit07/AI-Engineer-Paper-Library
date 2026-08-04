# GraphRAG

Related: [GraphRAG](../papers/06_Retrieval_RAG/From_Local_to_Global_A_Graph_RAG_Approach_to_Query-Focused_Summarization.md)

```mermaid
flowchart TB
    CORPUS["Document corpus"] --> EXTRACT["LLM extracts entities and relationships from each chunk"]
    EXTRACT --> GRAPH["Knowledge graph (entities = nodes, relationships = edges)"]

    GRAPH --> CLUSTER["Community detection (e.g. Leiden algorithm)\ngroups related entities into communities"]
    CLUSTER --> SUMM["LLM generates a summary for each community\n(hierarchical: local communities -> higher-level communities)"]
    SUMM --> STORE["Community summaries stored at multiple levels of the hierarchy"]

    QUERY["User query (often broad/global, e.g. 'what are the main themes?')"] --> MAP["Map step: each relevant community summary\nanswers the query independently"]
    STORE --> MAP
    MAP --> REDUCE["Reduce step: LLM combines partial answers\ninto one final response"]
    REDUCE --> ANSWER["Final answer"]
```

Standard RAG retrieves individual chunks, which struggles with "global" questions that require synthesizing information spread across an entire corpus (e.g. "summarize the key themes of this dataset"). GraphRAG instead pre-builds a knowledge graph and a hierarchy of community summaries offline, then answers a query with a map-reduce pass over the relevant summaries — trading offline indexing cost for much better coverage on holistic, corpus-wide questions.

[Back to diagrams index](README.md)
