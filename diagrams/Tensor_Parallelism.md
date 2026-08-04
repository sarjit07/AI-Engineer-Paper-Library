# Tensor Parallelism

Related: [Megatron-LM](../papers/03_Training/Megatron-LM_Training_Multi-Billion_Parameter_Language_Models_Using_Model_Paralle.md)

```mermaid
flowchart TB
    X["Input activation X (replicated on both GPUs)"] --> SPLIT

    subgraph SPLIT["Column-parallel linear layer: weight matrix A split by columns"]
        direction LR
        A1["GPU 1: A_1 (columns 1..k)"] --> Y1["Y_1 = X * A_1"]
        A2["GPU 2: A_2 (columns k+1..n)"] --> Y2["Y_2 = X * A_2"]
    end

    Y1 --> GELU1["GeLU(Y_1)"]
    Y2 --> GELU2["GeLU(Y_2)"]

    GELU1 --> RSPLIT
    GELU2 --> RSPLIT

    subgraph RSPLIT["Row-parallel linear layer: weight matrix B split by rows"]
        direction LR
        B1["GPU 1: B_1 (rows 1..k)"] --> Z1["Z_1 = GeLU(Y_1) * B_1"]
        B2["GPU 2: B_2 (rows k+1..n)"] --> Z2["Z_2 = GeLU(Y_2) * B_2"]
    end

    Z1 --> ALLREDUCE["All-reduce: Z = Z_1 + Z_2"]
    Z2 --> ALLREDUCE
    ALLREDUCE --> OUT["Output (replicated on both GPUs)"]
```

Megatron-LM's key trick for the MLP block: split the first matrix by columns (no communication needed — each GPU computes an independent slice of the hidden dimension) and the second matrix by rows, so their product only needs a single all-reduce at the very end instead of after every matrix multiply. The same column/row-split pattern is applied to the attention block's Q/K/V and output projections, splitting by attention head.

[Back to diagrams index](README.md)
