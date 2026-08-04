# Mixture-of-Experts (MoE)

Related: [Sparsely-Gated MoE](../papers/02_Transformer_LLM_Architecture/Outrageously_Large_Neural_Networks_The_Sparsely-Gated_Mixture-of-Experts_Layer.md), [Mixtral](../papers/02_Transformer_LLM_Architecture/Mixtral_of_Experts.md), [GShard](../papers/03_Training/GShard_Scaling_Giant_Models_with_Conditional_Computation_and_Automatic_Sharding.md), [Switch Transformer](../papers/09_AI_Infrastructure/Switch_Transformer_Scaling_to_Trillion_Parameter_Models_with_Simple_and_Efficien.md)

```mermaid
flowchart TB
    TOKEN["Token representation x"] --> GATE["Gating network (router): softmax over expert scores"]

    GATE -- "top-k experts selected per token" --> ROUTE{"Router"}

    ROUTE --> E1["Expert 1 (FFN)"]
    ROUTE --> E2["Expert 2 (FFN)"]
    ROUTE --> E3["Expert 3 (FFN)"]
    ROUTE -.-> EN["Expert N (FFN) -- not selected for this token"]

    E1 --> COMBINE["Weighted combine (gate weights)"]
    E2 --> COMBINE
    E3 --> COMBINE

    COMBINE --> OUT["Output representation"]

    LB["Auxiliary load-balancing loss"] -. "encourages uniform expert utilization" .-> GATE
```

Only the top-k experts (k=1 for Switch Transformer, k=2 for Mixtral/GShard) run their feed-forward computation per token — total parameter count grows with the number of experts, but the compute (FLOPs) per token stays roughly constant, which is the whole point: more capacity without proportionally more compute.

[Back to diagrams index](README.md)
