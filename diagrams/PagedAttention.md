# PagedAttention

Related: [PagedAttention / vLLM](../papers/08_Serving/Efficient_Memory_Management_for_Large_Language_Model_Serving_with_PagedAttention.md)

```mermaid
flowchart LR
    subgraph Logical["Logical KV cache (per request, contiguous view)"]
        L0["block 0"] --> L1["block 1"] --> L2["block 2"] --> L3["block 3"]
    end

    subgraph Table["Block table (per request)"]
        T0["logical 0 -> physical 7"]
        T1["logical 1 -> physical 2"]
        T2["logical 2 -> physical 9"]
        T3["logical 3 -> physical 4"]
    end

    subgraph Physical["Physical KV cache blocks (GPU memory, non-contiguous)"]
        P2["physical block 2"]
        P4["physical block 4"]
        P7["physical block 7"]
        P9["physical block 9"]
        PFREE["free blocks (shared pool)"]
    end

    L0 -.-> T0 -.-> P7
    L1 -.-> T1 -.-> P2
    L2 -.-> T2 -.-> P9
    L3 -.-> T3 -.-> P4
```

Modeled directly on OS virtual memory paging: each request's KV cache is split into fixed-size blocks that don't need to be contiguous in physical GPU memory — a per-request block table maps logical block indices to physical block locations. This eliminates the internal/external fragmentation that plagued earlier contiguous-allocation KV caches, and lets identical prefixes (e.g. a shared system prompt) across requests point at the same physical blocks (copy-on-write), which is what makes efficient prefix sharing possible.

[Back to diagrams index](README.md)
