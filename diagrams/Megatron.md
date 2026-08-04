# Megatron-LM (Tensor + Pipeline Parallelism)

Related: [Megatron-LM](../papers/03_Training/Megatron-LM_Training_Multi-Billion_Parameter_Language_Models_Using_Model_Paralle.md)

```mermaid
flowchart TB
    subgraph Node1["Pipeline stage 1 (layers 1-8), e.g. 4 GPUs, tensor-parallel"]
        direction LR
        N1G1["GPU 1: attention/MLP shard A"]
        N1G2["GPU 2: attention/MLP shard B"]
        N1G3["GPU 3: attention/MLP shard C"]
        N1G4["GPU 4: attention/MLP shard D"]
        N1G1 <-->|"all-reduce"| N1G2
        N1G2 <-->|"all-reduce"| N1G3
        N1G3 <-->|"all-reduce"| N1G4
    end

    subgraph Node2["Pipeline stage 2 (layers 9-16), 4 GPUs, tensor-parallel"]
        direction LR
        N2G1["GPU 5"]
        N2G2["GPU 6"]
        N2G3["GPU 7"]
        N2G4["GPU 8"]
        N2G1 <-->|"all-reduce"| N2G2
        N2G2 <-->|"all-reduce"| N2G3
        N2G3 <-->|"all-reduce"| N2G4
    end

    Node1 -- "activations (pipeline send/recv)" --> Node2
```

Two axes of parallelism combine: **tensor parallelism** splits individual attention/MLP weight matrices across GPUs within a stage (fast all-reduce over a high-bandwidth NVLink domain), and **pipeline parallelism** splits the model's layers across stages (cheaper cross-node send/recv of activations). Data parallelism is typically layered on top of both.

[Back to diagrams index](README.md)
