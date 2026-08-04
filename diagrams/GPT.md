# GPT (Decoder-Only Autoregressive Transformer)

Related: [GPT-1](../papers/02_Transformer_LLM_Architecture/Improving_Language_Understanding_by_Generative_Pre-Training.md), [GPT-2](../papers/02_Transformer_LLM_Architecture/Language_Models_are_Unsupervised_Multitask_Learners.md), [GPT-3](../papers/02_Transformer_LLM_Architecture/Language_Models_are_Few-Shot_Learners.md)

```mermaid
flowchart TB
    TOK["Token embeddings + positional embeddings"] --> BLOCK1

    subgraph BLOCK1["Decoder Block 1"]
        direction TB
        B1_LN1["LayerNorm"] --> B1_ATT["Causal (masked) self-attention"]
        B1_ATT --> B1_RES1["Residual add"]
        B1_RES1 --> B1_LN2["LayerNorm"]
        B1_LN2 --> B1_FFN["Feed-Forward (MLP, GELU)"]
        B1_FFN --> B1_RES2["Residual add"]
    end

    BLOCK1 --> DOTS["... x N decoder blocks"] --> BLOCKN["Decoder Block N"]
    BLOCKN --> LNF["Final LayerNorm"]
    LNF --> HEAD["Linear head -> vocab logits"]
    HEAD --> SAMPLE["Sample next token"]
    SAMPLE -- "append to sequence, repeat" --> TOK
```

Each token can only attend to itself and earlier tokens (causal mask) — this is what makes generation autoregressive: one new token is produced per forward pass, appended to the input, and fed back in.

[Back to diagrams index](README.md)
