# LLaMA Decoder Block

Related: [LLaMA](../papers/02_Transformer_LLM_Architecture/LLaMA_Open_and_Efficient_Foundation_Language_Models.md), [Llama 2](../papers/02_Transformer_LLM_Architecture/Llama_2_Open_Foundation_and_Fine-Tuned_Chat_Models.md)

```mermaid
flowchart TB
    IN["Input embeddings"] --> RMS1["RMSNorm (pre-norm)"]
    RMS1 --> ATT["Self-Attention with Rotary Position Embeddings (RoPE) + Grouped-Query Attention (Llama 2/3)"]
    ATT --> RES1["Residual add"]
    RES1 --> RMS2["RMSNorm (pre-norm)"]
    RMS2 --> SWIGLU["SwiGLU Feed-Forward Network"]
    SWIGLU --> RES2["Residual add"]
    RES2 --> NEXT["-> next decoder block (xN)"]
```

Differences from the original GPT-style decoder block: **RMSNorm** instead of LayerNorm (cheaper, no mean-centering), **RoPE** instead of learned/absolute positional embeddings (rotates Q/K by a position-dependent angle so relative position is encoded directly in the dot product), **SwiGLU** instead of a plain ReLU/GELU MLP, and (from Llama 2 onward) **grouped-query attention** — multiple query heads share a smaller set of key/value heads to cut KV-cache size at inference time.

[Back to diagrams index](README.md)
