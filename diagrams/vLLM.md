# vLLM Serving Pipeline

Related: [PagedAttention / vLLM](../papers/08_Serving/Efficient_Memory_Management_for_Large_Language_Model_Serving_with_PagedAttention.md), [Orca](../papers/08_Serving/Orca_A_Distributed_Serving_System_for_Transformer-Based_Generative_Models.md)

```mermaid
sequenceDiagram
    participant C as Clients
    participant S as Scheduler (continuous batching)
    participant KV as PagedAttention KV Cache Manager
    participant GPU as Model Executor (GPU)

    C->>S: Request 1 (prompt)
    C->>S: Request 2 (prompt)
    S->>KV: Allocate KV blocks for new requests
    S->>GPU: Batch = {Req1: prefill, Req2: prefill}
    GPU-->>S: Generated token for Req1, Req2

    Note over S,GPU: Iteration-level scheduling: at every step,<br/>finished requests leave the batch and new<br/>requests join -- no waiting for the whole batch to finish

    C->>S: Request 3 (prompt) arrives mid-flight
    S->>KV: Allocate KV blocks for Req3
    S->>GPU: Batch = {Req1: decode, Req2: decode, Req3: prefill}
    GPU-->>S: Next tokens for Req1, Req2, Req3
    S->>KV: Free KV blocks for any completed request
    S-->>C: Stream tokens back per request
```

Two ideas compound here: **continuous (iteration-level) batching** (from Orca) means the GPU batch is re-formed at every decoding step instead of waiting for a static batch to fully finish, and **PagedAttention** means the KV cache for that ever-changing batch can be allocated/freed in small non-contiguous blocks without fragmentation. Together they're what let vLLM keep GPU utilization high under highly variable request lengths.

[Back to diagrams index](README.md)
