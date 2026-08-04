# AutoGen Multi-Agent Conversation

Related: [AutoGen](../papers/07_Agents/AutoGen_Enabling_Next-Gen_LLM_Applications_via_Multi-Agent_Conversation.md)

```mermaid
sequenceDiagram
    participant U as User Proxy Agent
    participant M as Group Chat Manager
    participant A as Assistant Agent (planner/coder)
    participant E as Executor Agent (runs code/tools)

    U->>M: Task description
    M->>A: Route turn to Assistant
    A->>M: Proposed plan / code
    M->>E: Route turn to Executor
    E->>E: Execute code / tool call
    E->>M: Execution result (or error)
    M->>A: Route turn back to Assistant with result
    A->>M: Refined solution (loop until done)
    M->>U: Final result, request human approval/feedback if configured
```

Agents communicate by exchanging messages orchestrated by a conversation manager rather than calling each other's functions directly — each agent (user proxy, assistant, executor, or a custom role) is just another participant with its own system prompt and tools, which is what makes the framework compositional: swap in new agent roles without changing the conversation protocol.

[Back to diagrams index](README.md)
