# DPO (Direct Preference Optimization)

Related: [Direct Preference Optimization](../papers/04_Alignment/Direct_Preference_Optimization_Your_Language_Model_is_Secretly_a_Reward_Model.md)

```mermaid
flowchart TB
    subgraph RLHF["RLHF pipeline"]
        direction TB
        R_DATA["Preference data (chosen y_w, rejected y_l)"] --> R_RM["Train separate Reward Model"]
        R_RM --> R_PPO["PPO reinforcement learning loop\n(sample, score, update policy)"]
        R_PPO --> R_OUT["Aligned policy"]
    end

    subgraph DPO["DPO pipeline"]
        direction TB
        D_DATA["Preference data (chosen y_w, rejected y_l)"] --> D_LOSS["Directly optimize policy with a\nclosed-form loss:\nmax log sigma(beta * [log(pi/pi_ref)(y_w) - log(pi/pi_ref)(y_l)])"]
        D_LOSS --> D_OUT["Aligned policy"]
    end
```

DPO's insight: the RLHF reward model's optimal policy has a closed-form relationship to the reward function, which means preference data can be turned directly into a classification-style loss on the *policy* itself — no separate reward model, no PPO sampling loop, no RL instability. Same theoretical optimum as RLHF under a Bradley-Terry preference model, reached with a simpler supervised objective.

[Back to diagrams index](README.md)
