# FlashAttention (IO-Aware Exact Attention)

Related: [FlashAttention](../papers/08_Serving/FlashAttention_Fast_and_Memory-Efficient_Exact_Attention_with_IO-Awareness.md)

```mermaid
flowchart TB
    subgraph HBM["High-Bandwidth Memory (HBM) -- large, slow"]
        Q["Q"]
        K["K"]
        V["V"]
        OUT["Output O"]
    end

    subgraph SRAM["On-chip SRAM -- tiny, fast"]
        direction TB
        LOOP["For each block of K, V:\n  load Q block, K block, V block into SRAM\n  compute partial attention scores S = QK^T (blockwise)\n  update running softmax (online softmax, no full N x N matrix materialized)\n  accumulate weighted V into output block"]
    end

    Q -- "tiled load" --> LOOP
    K -- "tiled load" --> LOOP
    V -- "tiled load" --> LOOP
    LOOP -- "write output block" --> OUT
```

The standard attention implementation materializes the full N×N attention matrix in HBM — that's what makes it memory-bandwidth-bound. FlashAttention **tiles** Q/K/V into blocks that fit in fast on-chip SRAM, computes attention block-by-block using an online (running) softmax so the full N×N matrix is never written to HBM, and only writes the final output back. Same exact result as standard attention, far fewer HBM reads/writes — the speedup comes from being IO-aware, not from an approximation.

[Back to diagrams index](README.md)
