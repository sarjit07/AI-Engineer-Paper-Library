# ReAct (Reason + Act)

Related: [ReAct](../papers/07_Agents/ReAct_Synergizing_Reasoning_and_Acting_in_Language_Models.md)

```mermaid
flowchart TB
    START["Task / question"] --> THOUGHT1["Thought: reason about what to do next"]
    THOUGHT1 --> ACTION1["Action: call a tool (search, calculator, API, ...)"]
    ACTION1 --> OBS1["Observation: result returned from the tool/environment"]
    OBS1 --> THOUGHT2["Thought: reason over the new observation"]
    THOUGHT2 --> DECISION{"Enough information to answer?"}
    DECISION -- "No" --> ACTION2["Action: call another tool"]
    ACTION2 --> OBS2["Observation"]
    OBS2 --> THOUGHT2
    DECISION -- "Yes" --> FINISH["Final answer"]
```

The key departure from plain Chain-of-Thought: reasoning traces (Thought) are interleaved with actual actions against an external environment (Action -> Observation), so the model's reasoning can be corrected by real feedback instead of drifting on its own unverified assumptions — this loop is the direct ancestor of essentially every modern LLM tool-use agent.

[Back to diagrams index](README.md)
