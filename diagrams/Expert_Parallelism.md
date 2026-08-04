# Expert Parallelism

Related: [GShard](../papers/03_Training/GShard_Scaling_Giant_Models_with_Conditional_Computation_and_Automatic_Sharding.md), [Switch Transformer](../papers/09_AI_Infrastructure/Switch_Transformer_Scaling_to_Trillion_Parameter_Models_with_Simple_and_Efficien.md)

```mermaid
flowchart TB
    subgraph GPU1["GPU 1: tokens {a, b, c}, hosts Expert 1"]
        T1["Local tokens a, b, c"] --> R1["Router (per-token top-1/top-2 expert choice)"]
    end
    subgraph GPU2["GPU 2: tokens {d, e, f}, hosts Expert 2"]
        T2["Local tokens d, e, f"] --> R2["Router"]
    end

    R1 -- "a, c -> stay on Expert 1" --> E1["Expert 1 (on GPU 1)"]
    R1 -- "b -> route to Expert 2" --> A2A1["All-to-all dispatch"]
    R2 -- "d, f -> stay on Expert 2" --> E2["Expert 2 (on GPU 2)"]
    R2 -- "e -> route to Expert 1" --> A2A1

    A2A1 --> E1
    A2A1 --> E2

    E1 --> A2A2["All-to-all combine (send results back to originating GPU)"]
    E2 --> A2A2
    A2A2 --> OUT1["Output tokens on GPU 1"]
    A2A2 --> OUT2["Output tokens on GPU 2"]
```

Unlike tensor parallelism, where every GPU does a slice of the *same* computation, expert parallelism gives each GPU a *different* full expert — tokens are dispatched over the network (all-to-all) to whichever GPU hosts the expert their router selected, processed, then routed back. This is why MoE training is communication-heavy (two all-to-all's per MoE layer) and why load-balancing losses matter: an imbalanced router sends too many tokens to one expert's GPU and starves the rest.

[Back to diagrams index](README.md)
