# FSDP (Fully Sharded Data Parallel)

Related: [PyTorch FSDP](../papers/03_Training/PyTorch_FSDP_Experiences_on_Scaling_Fully_Sharded_Data_Parallel.md)

```mermaid
sequenceDiagram
    participant G1 as GPU 1 (shard 1)
    participant G2 as GPU 2 (shard 2)

    Note over G1,G2: At rest: each GPU holds only its shard of params/grads/optimizer state

    G1->>G2: All-gather: exchange param shards
    G2->>G1: All-gather: exchange param shards
    Note over G1,G2: Both GPUs now temporarily hold full params for this layer
    G1->>G1: Forward pass (this layer)
    G2->>G2: Forward pass (this layer)
    Note over G1,G2: Full params freed immediately after use

    G1->>G1: ... repeat all-gather/forward per layer ...

    Note over G1,G2: Backward pass, same pattern
    G1->>G2: All-gather params again for backward
    G1->>G1: Compute local gradients
    G1->>G2: Reduce-scatter: average and shard gradients
    G2->>G1: Reduce-scatter: average and shard gradients
    Note over G1,G2: Each GPU ends with only its shard of the (averaged) gradient
```

FSDP is PyTorch-native and functionally equivalent to ZeRO Stage 3: parameters, gradients, and optimizer state are all sharded at rest and materialized in full only transiently, layer by layer, via all-gather — freed again immediately after use to keep peak memory low.

[Back to diagrams index](README.md)
