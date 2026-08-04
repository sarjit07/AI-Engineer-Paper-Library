# Transformer (Encoder-Decoder)

Related: [Attention Is All You Need](../papers/02_Transformer_LLM_Architecture/Attention_Is_All_You_Need.md)

```mermaid
flowchart TB
    subgraph Encoder["Encoder (xN)"]
        direction TB
        E_IN["Input Embeddings + Positional Encoding"] --> E_MHA["Multi-Head Self-Attention"]
        E_MHA --> E_ADD1["Add & Norm"]
        E_ADD1 --> E_FFN["Feed-Forward Network"]
        E_FFN --> E_ADD2["Add & Norm"]
    end

    subgraph Decoder["Decoder (xN)"]
        direction TB
        D_IN["Output Embeddings + Positional Encoding"] --> D_MMHA["Masked Multi-Head Self-Attention"]
        D_MMHA --> D_ADD1["Add & Norm"]
        D_ADD1 --> D_CROSS["Cross-Attention (Q from decoder, K/V from encoder)"]
        D_CROSS --> D_ADD2["Add & Norm"]
        D_ADD2 --> D_FFN["Feed-Forward Network"]
        D_FFN --> D_ADD3["Add & Norm"]
    end

    E_ADD2 -- "K, V" --> D_CROSS
    D_ADD3 --> LINEAR["Linear"] --> SOFTMAX["Softmax"] --> OUT["Output token probabilities"]
```

[Back to diagrams index](README.md)
