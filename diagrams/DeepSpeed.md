# DeepSpeed / ZeRO Stages

Related: [ZeRO](../papers/03_Training/ZeRO_Memory_Optimizations_Toward_Training_Trillion_Parameter_Models.md), [DeepSpeed](../papers/03_Training/DeepSpeed_System_Optimizations_Enable_Training_Deep_Learning_Models_with_Over_10.md)

```mermaid
flowchart TB
    subgraph Baseline["Data Parallelism (baseline): every GPU holds a full copy"]
        G1["GPU 1: params + grads + optimizer states (full)"]
        G2["GPU 2: params + grads + optimizer states (full)"]
    end

    subgraph Z1["ZeRO Stage 1: shard optimizer states"]
        Z1G1["GPU 1: params (full) + grads (full) + optimizer states (shard 1)"]
        Z1G2["GPU 2: params (full) + grads (full) + optimizer states (shard 2)"]
    end

    subgraph Z2["ZeRO Stage 2: + shard gradients"]
        Z2G1["GPU 1: params (full) + grads (shard 1) + optimizer states (shard 1)"]
        Z2G2["GPU 2: params (full) + grads (shard 2) + optimizer states (shard 2)"]
    end

    subgraph Z3["ZeRO Stage 3: + shard parameters"]
        Z3G1["GPU 1: params (shard 1) + grads (shard 1) + optimizer states (shard 1)"]
        Z3G2["GPU 2: params (shard 2) + grads (shard 2) + optimizer states (shard 2)"]
        NOTE["Full params for a layer are all-gathered\njust before that layer's forward/backward,\nthen freed again"]
    end
```

Each stage removes one more source of full-model redundancy across data-parallel replicas. Memory per GPU drops roughly linearly with the number of GPUs at Stage 3, at the cost of extra communication (all-gather parameters just-in-time for each layer, reduce-scatter gradients afterward) — the tradeoff that later motivated FSDP's very similar design in PyTorch.

[Back to diagrams index](README.md)
