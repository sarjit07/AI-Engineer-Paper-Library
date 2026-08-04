# BERT (Encoder-Only, Bidirectional)

Related: [BERT](../papers/02_Transformer_LLM_Architecture/BERT_Pre-training_of_Deep_Bidirectional_Transformers_for_Language_Understanding.md)

```mermaid
flowchart TB
    IN["Input: [CLS] Sentence A [SEP] Sentence B [SEP]"] --> EMB["Token + Segment + Position Embeddings"]
    EMB --> ENC["Bidirectional Transformer Encoder (xN layers, full self-attention, no causal mask)"]
    ENC --> CLS_OUT["[CLS] representation"]
    ENC --> TOK_OUT["Per-token representations"]

    CLS_OUT --> NSP["Next Sentence Prediction head (binary classifier)"]
    TOK_OUT --> MLM["Masked Language Model head (predict masked tokens)"]

    subgraph Pretraining objectives
        NSP
        MLM
    end

    TOK_OUT --> FT["Fine-tuning: add a task-specific head (classification, QA, NER, ...)"]
```

Unlike GPT's causal mask, every token attends to every other token in both directions — BERT sees the whole sentence at once, which is why it can't generate text autoregressively but excels at understanding tasks.

[Back to diagrams index](README.md)
