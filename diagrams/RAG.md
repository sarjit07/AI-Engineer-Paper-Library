# Retrieval-Augmented Generation (RAG)

Related: [RAG](../papers/06_Retrieval_RAG/Retrieval-Augmented_Generation_for_Knowledge-Intensive_NLP_Tasks.md), [DPR](../papers/06_Retrieval_RAG/Dense_Passage_Retrieval_for_Open-Domain_Question_Answering.md)

```mermaid
flowchart LR
    Q["User query"] --> ENC["Query encoder (e.g. DPR question encoder)"]
    ENC --> QVEC["Query embedding"]

    subgraph Index["Document index (precomputed)"]
        DOCS["Corpus"] --> DENC["Document encoder"] --> DVEC["Document embeddings (dense vector index)"]
    end

    QVEC -- "similarity search (top-k)" --> DVEC
    DVEC --> RETRIEVED["Top-k retrieved passages"]

    RETRIEVED --> PROMPT["Prompt = query + retrieved passages"]
    Q --> PROMPT
    PROMPT --> GEN["Generator (seq2seq / LLM)"]
    GEN --> ANSWER["Answer, grounded in retrieved evidence"]
```

The generator never has to memorize facts in its weights — it conditions on whatever the retriever surfaces at inference time, which is what lets a RAG system's knowledge be updated by editing the corpus rather than retraining the model.

[Back to diagrams index](README.md)
