# Diagrams

Mermaid diagrams for the architectures and systems covered in the library. Each file is self-contained (renders natively on GitHub) and links back to the relevant paper(s).

| Diagram | Related paper(s) |
|---|---|
| [Transformer](Transformer.md) | [Attention Is All You Need](../papers/02_Transformer_LLM_Architecture/Attention_Is_All_You_Need.md) |
| [GPT (decoder-only)](GPT.md) | [GPT-1](../papers/02_Transformer_LLM_Architecture/Improving_Language_Understanding_by_Generative_Pre-Training.md), [GPT-2](../papers/02_Transformer_LLM_Architecture/Language_Models_are_Unsupervised_Multitask_Learners.md), [GPT-3](../papers/02_Transformer_LLM_Architecture/Language_Models_are_Few-Shot_Learners.md) |
| [BERT (encoder-only)](BERT.md) | [BERT](../papers/02_Transformer_LLM_Architecture/BERT_Pre-training_of_Deep_Bidirectional_Transformers_for_Language_Understanding.md) |
| [LLaMA](LLaMA.md) | [LLaMA](../papers/02_Transformer_LLM_Architecture/LLaMA_Open_and_Efficient_Foundation_Language_Models.md), [Llama 2](../papers/02_Transformer_LLM_Architecture/Llama_2_Open_Foundation_and_Fine-Tuned_Chat_Models.md) |
| [Mixture-of-Experts (MoE)](MoE.md) | [Sparsely-Gated MoE](../papers/02_Transformer_LLM_Architecture/Outrageously_Large_Neural_Networks_The_Sparsely-Gated_Mixture-of-Experts_Layer.md), [Mixtral](../papers/02_Transformer_LLM_Architecture/Mixtral_of_Experts.md) |
| [FlashAttention](FlashAttention.md) | [FlashAttention](../papers/08_Serving/FlashAttention_Fast_and_Memory-Efficient_Exact_Attention_with_IO-Awareness.md) |
| [PagedAttention](PagedAttention.md) | [PagedAttention / vLLM](../papers/08_Serving/Efficient_Memory_Management_for_Large_Language_Model_Serving_with_PagedAttention.md) |
| [vLLM serving pipeline](vLLM.md) | [PagedAttention / vLLM](../papers/08_Serving/Efficient_Memory_Management_for_Large_Language_Model_Serving_with_PagedAttention.md), [Orca](../papers/08_Serving/Orca_A_Distributed_Serving_System_for_Transformer-Based_Generative_Models.md) |
| [RAG](RAG.md) | [Retrieval-Augmented Generation](../papers/06_Retrieval_RAG/Retrieval-Augmented_Generation_for_Knowledge-Intensive_NLP_Tasks.md) |
| [ReAct](ReAct.md) | [ReAct](../papers/07_Agents/ReAct_Synergizing_Reasoning_and_Acting_in_Language_Models.md) |
| [AutoGen](AutoGen.md) | [AutoGen](../papers/07_Agents/AutoGen_Enabling_Next-Gen_LLM_Applications_via_Multi-Agent_Conversation.md) |
| [DeepSpeed / ZeRO](DeepSpeed.md) | [ZeRO](../papers/03_Training/ZeRO_Memory_Optimizations_Toward_Training_Trillion_Parameter_Models.md), [DeepSpeed](../papers/03_Training/DeepSpeed_System_Optimizations_Enable_Training_Deep_Learning_Models_with_Over_10.md) |
| [FSDP](FSDP.md) | [PyTorch FSDP](../papers/03_Training/PyTorch_FSDP_Experiences_on_Scaling_Fully_Sharded_Data_Parallel.md) |
| [Megatron-LM](Megatron.md) | [Megatron-LM](../papers/03_Training/Megatron-LM_Training_Multi-Billion_Parameter_Language_Models_Using_Model_Paralle.md) |
| [Pipeline Parallelism](Pipeline_Parallelism.md) | [GPipe](../papers/03_Training/GPipe_Efficient_Training_of_Giant_Neural_Networks_using_Pipeline_Parallelism.md), [PipeDream](../papers/09_AI_Infrastructure/PipeDream_Generalized_Pipeline_Parallelism_for_DNN_Training.md) |
| [Tensor Parallelism](Tensor_Parallelism.md) | [Megatron-LM](../papers/03_Training/Megatron-LM_Training_Multi-Billion_Parameter_Language_Models_Using_Model_Paralle.md) |
| [Expert Parallelism](Expert_Parallelism.md) | [GShard](../papers/03_Training/GShard_Scaling_Giant_Models_with_Conditional_Computation_and_Automatic_Sharding.md), [Switch Transformer](../papers/09_AI_Infrastructure/Switch_Transformer_Scaling_to_Trillion_Parameter_Models_with_Simple_and_Efficien.md) |
| [RLHF](RLHF.md) | [InstructGPT](../papers/04_Alignment/Training_Language_Models_to_Follow_Instructions_with_Human_Feedback.md) |
| [DPO](DPO.md) | [Direct Preference Optimization](../papers/04_Alignment/Direct_Preference_Optimization_Your_Language_Model_is_Secretly_a_Reward_Model.md) |
| [GraphRAG](GraphRAG.md) | [GraphRAG](../papers/06_Retrieval_RAG/From_Local_to_Global_A_Graph_RAG_Approach_to_Query-Focused_Summarization.md) |

[Back to README](../README.md)
