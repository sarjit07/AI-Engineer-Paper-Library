# RLHF (Reinforcement Learning from Human Feedback)

Related: [InstructGPT](../papers/04_Alignment/Training_Language_Models_to_Follow_Instructions_with_Human_Feedback.md), [Deep RL from Human Preferences](../papers/04_Alignment/Deep_Reinforcement_Learning_from_Human_Preferences.md)

```mermaid
flowchart TB
    PRETRAIN["Pretrained LLM"] --> SFT_STEP["Step 1: Supervised Fine-Tuning (SFT)\non human-written demonstrations"]
    SFT_STEP --> SFT_MODEL["SFT model"]

    SFT_MODEL --> SAMPLE["Step 2: sample multiple completions per prompt"]
    SAMPLE --> RANK["Human labelers rank completions best-to-worst"]
    RANK --> RM_TRAIN["Train Reward Model (RM) to predict\nhuman preference (pairwise loss)"]
    RM_TRAIN --> RM["Reward Model"]

    SFT_MODEL --> POLICY["Step 3: Policy = SFT model (initial)"]
    POLICY --> GEN["Generate response to prompt"]
    GEN --> SCORE["Reward Model scores the response"]
    SCORE --> KL["Subtract KL penalty vs. SFT model\n(prevents reward over-optimization / drift)"]
    KL --> PPO["PPO update: adjust policy to increase reward"]
    PPO --> POLICY
```

Three stages, in order: supervised fine-tuning on demonstrations, reward modeling from human preference comparisons, and PPO reinforcement learning against that reward model (with a KL penalty back to the SFT model so the policy doesn't drift into degenerate reward-hacking outputs). DPO ([see diagram](DPO.md)) was designed to collapse stages 2-3 into a single supervised loss.

[Back to diagrams index](README.md)
