# Reading Roadmap

A phase-by-phase curriculum through all 142 papers. Each phase lists its papers in the order they're meant to be read (a paper's `Prerequisites` field in its own file tells you exactly which earlier papers it assumes). Use this alongside [PAPER_INDEX.md](PAPER_INDEX.md) for the flat master table, or the per-theme `papers/<theme>/README.md` files for status tracking.

Pace guidance: at roughly 3-4 papers/week (a realistic pace once you include implementation/rereading time), the full 142-paper sequence takes about a year. The [6-month plan](#6-month-plan) below is the same sequence at double pace, stopping after Serving (Phase 7) and deferring the vision/multimodal/diffusion/robotics phases.

---

## Phase 1 — Foundations

The shared recent vocabulary this library assumes: residual networks, normalization, length extrapolation, and scaling laws. (This library is scoped to papers from the last ~10 years, so the older lineage this phase would otherwise start with — backprop, LeNet, AlexNet, Adam, word2vec/GloVe, the original Bahdanau attention paper — isn't included here; read up on those separately if you want the full historical arc before continuing.)

- [Deep Residual Learning for Image Recognition (ResNet)](papers/01_Foundations/Deep_Residual_Learning_for_Image_Recognition.md) — CVPR 2016
- [Layer Normalization](papers/01_Foundations/Layer_Normalization.md) — arXiv 2016
- [Train Short, Test Long (ALiBi)](papers/01_Foundations/Train_Short_Test_Long_Attention_with_Linear_Biases_Enables_Input_Length_Extrapol.md) — ICLR 2022
- [Scaling Laws for Neural Language Models](papers/01_Foundations/Scaling_Laws_for_Neural_Language_Models.md) — arXiv 2020

## Phase 2 — Transformer & LLM Architecture

The Transformer itself, then the GPT/BERT/PaLM/LLaMA lineages, MoE, state-space alternatives, and long-context handling.

- [Attention Is All You Need](papers/02_Transformer_LLM_Architecture/Attention_Is_All_You_Need.md) — NeurIPS 2017
- [BERT](papers/02_Transformer_LLM_Architecture/BERT_Pre-training_of_Deep_Bidirectional_Transformers_for_Language_Understanding.md) — NAACL 2019
- [Improving Language Understanding by Generative Pre-Training (GPT-1)](papers/02_Transformer_LLM_Architecture/Improving_Language_Understanding_by_Generative_Pre-Training.md) — OpenAI Technical Report 2018
- [Language Models are Unsupervised Multitask Learners (GPT-2)](papers/02_Transformer_LLM_Architecture/Language_Models_are_Unsupervised_Multitask_Learners.md) — OpenAI Technical Report 2019
- [Language Models are Few-Shot Learners (GPT-3)](papers/02_Transformer_LLM_Architecture/Language_Models_are_Few-Shot_Learners.md) — NeurIPS 2020
- [PaLM](papers/02_Transformer_LLM_Architecture/PaLM_Scaling_Language_Modeling_with_Pathways.md) — arXiv / JMLR 2022
- [Training Compute-Optimal LLMs (Chinchilla)](papers/02_Transformer_LLM_Architecture/Training_Compute-Optimal_Large_Language_Models.md) — arXiv 2022
- [LLaMA](papers/02_Transformer_LLM_Architecture/LLaMA_Open_and_Efficient_Foundation_Language_Models.md) — arXiv 2023
- [Llama 2](papers/02_Transformer_LLM_Architecture/Llama_2_Open_Foundation_and_Fine-Tuned_Chat_Models.md) — arXiv 2023
- [The Llama 3 Herd of Models](papers/02_Transformer_LLM_Architecture/The_Llama_3_Herd_of_Models.md) — arXiv 2024
- [Sparsely-Gated Mixture-of-Experts Layer](papers/02_Transformer_LLM_Architecture/Outrageously_Large_Neural_Networks_The_Sparsely-Gated_Mixture-of-Experts_Layer.md) — ICLR 2017
- [Mixtral of Experts](papers/02_Transformer_LLM_Architecture/Mixtral_of_Experts.md) — arXiv 2024
- [Mamba](papers/02_Transformer_LLM_Architecture/Mamba_Linear-Time_Sequence_Modeling_with_Selective_State_Spaces.md) — arXiv 2023
- [RWKV](papers/02_Transformer_LLM_Architecture/RWKV_Reinventing_RNNs_for_the_Transformer_Era.md) — EMNLP Findings 2023
- [Longformer](papers/02_Transformer_LLM_Architecture/Longformer_The_Long-Document_Transformer.md) — arXiv 2020
- [Lost in the Middle](papers/02_Transformer_LLM_Architecture/Lost_in_the_Middle_How_Language_Models_Use_Long_Contexts.md) — TACL 2023

## Phase 3 — Training & AI Infrastructure

How these models get built at scale: parallelism strategies, memory optimization, distributed systems, and the frameworks underneath everything else.

**Training:**
- [Training Deep Nets with Sublinear Memory Cost](papers/03_Training/Training_Deep_Nets_with_Sublinear_Memory_Cost.md) — arXiv 2016
- [Mixed Precision Training](papers/03_Training/Mixed_Precision_Training.md) — ICLR 2018
- [Parameter-Efficient Transfer Learning for NLP](papers/03_Training/Parameter-Efficient_Transfer_Learning_for_NLP.md) — ICML 2019
- [Megatron-LM](papers/03_Training/Megatron-LM_Training_Multi-Billion_Parameter_Language_Models_Using_Model_Paralle.md) — arXiv 2019
- [GPipe](papers/03_Training/GPipe_Efficient_Training_of_Giant_Neural_Networks_using_Pipeline_Parallelism.md) — NeurIPS 2019
- [ZeRO](papers/03_Training/ZeRO_Memory_Optimizations_Toward_Training_Trillion_Parameter_Models.md) — SC 2020
- [DeepSpeed](papers/03_Training/DeepSpeed_System_Optimizations_Enable_Training_Deep_Learning_Models_with_Over_10.md) — KDD 2020
- [GShard](papers/03_Training/GShard_Scaling_Giant_Models_with_Conditional_Computation_and_Automatic_Sharding.md) — arXiv 2020
- [PyTorch FSDP](papers/03_Training/PyTorch_FSDP_Experiences_on_Scaling_Fully_Sharded_Data_Parallel.md) — VLDB 2023
- [Reducing Activation Recomputation in Large Transformer Models](papers/03_Training/Reducing_Activation_Recomputation_in_Large_Transformer_Models.md) — MLSys 2023
- [FP8 Formats for Deep Learning](papers/03_Training/FP8_Formats_for_Deep_Learning.md) — arXiv 2022
- [LoRA](papers/03_Training/LoRA_Low-Rank_Adaptation_of_Large_Language_Models.md) — ICLR 2022
- [QLoRA](papers/03_Training/QLoRA_Efficient_Finetuning_of_Quantized_LLMs.md) — NeurIPS 2023
- [Efficient Large-Scale LM Training on GPU Clusters Using Megatron-LM](papers/03_Training/Efficient_Large-Scale_Language_Model_Training_on_GPU_Clusters_Using_Megatron-LM.md) — SC 2021

**AI Infrastructure:**
- [TensorFlow](papers/09_AI_Infrastructure/TensorFlow_A_System_for_Large-Scale_Machine_Learning.md) — OSDI 2016
- [Horovod](papers/09_AI_Infrastructure/Horovod_Fast_and_Easy_Distributed_Deep_Learning_in_TensorFlow.md) — arXiv 2018
- [PyTorch](papers/09_AI_Infrastructure/PyTorch_An_Imperative_Style_High-Performance_Deep_Learning_Library.md) — NeurIPS 2019
- [Clipper](papers/09_AI_Infrastructure/Clipper_A_Low-Latency_Online_Prediction_Serving_System.md) — NSDI 2017
- [Gandiva](papers/09_AI_Infrastructure/Gandiva_Introspective_Cluster_Scheduling_for_Deep_Learning.md) — OSDI 2018
- [Ray](papers/09_AI_Infrastructure/Ray_A_Distributed_Framework_for_Emerging_AI_Applications.md) — OSDI 2018
- [PipeDream](papers/09_AI_Infrastructure/PipeDream_Generalized_Pipeline_Parallelism_for_DNN_Training.md) — SOSP 2019
- [GShard](papers/09_AI_Infrastructure/GShard_Scaling_Giant_Models_with_Conditional_Computation_and_Automatic_Sharding.md) — arXiv 2020
- [Switch Transformer](papers/09_AI_Infrastructure/Switch_Transformer_Scaling_to_Trillion_Parameter_Models_with_Simple_and_Efficien.md) — JMLR 2022
- [Alpa](papers/09_AI_Infrastructure/Alpa_Automating_Inter-_and_Intra-Operator_Parallelism_for_Distributed_Deep_Learn.md) — OSDI 2022
- [CheckFreq](papers/09_AI_Infrastructure/CheckFreq_Frequent_Fine-Grained_DNN_Checkpointing.md) — FAST 2021
- [Varuna](papers/09_AI_Infrastructure/Varuna_Scalable_Low-cost_Training_of_Massive_Deep_Learning_Models.md) — EuroSys 2022
- [Efficient Large-Scale LM Training on GPU Clusters Using Megatron-LM](papers/09_AI_Infrastructure/Efficient_Large-Scale_Language_Model_Training_on_GPU_Clusters_Using_Megatron-LM.md) — SC 2021
- [Efficient Memory Management with PagedAttention](papers/09_AI_Infrastructure/Efficient_Memory_Management_for_Large_Language_Model_Serving_with_PagedAttention.md) — SOSP 2023

## Phase 4 — Alignment & Reasoning

How a raw pretrained model becomes a steerable, useful assistant, and how it learns to reason step by step instead of pattern-matching a single answer.

**Alignment:**
- [Deep RL from Human Preferences](papers/04_Alignment/Deep_Reinforcement_Learning_from_Human_Preferences.md) — NeurIPS 2017
- [Learning to Summarize from Human Feedback](papers/04_Alignment/Learning_to_Summarize_from_Human_Feedback.md) — NeurIPS 2020
- [InstructGPT / RLHF](papers/04_Alignment/Training_Language_Models_to_Follow_Instructions_with_Human_Feedback.md) — NeurIPS 2022
- [Constitutional AI](papers/04_Alignment/Constitutional_AI_Harmlessness_from_AI_Feedback.md) — arXiv (Anthropic) 2022
- [Direct Preference Optimization (DPO)](papers/04_Alignment/Direct_Preference_Optimization_Your_Language_Model_is_Secretly_a_Reward_Model.md) — NeurIPS 2023
- [IPO](papers/04_Alignment/A_General_Theoretical_Paradigm_to_Understand_Learning_from_Human_Preferences.md) — AISTATS 2024
- [ORPO](papers/04_Alignment/ORPO_Monolithic_Preference_Optimization_without_Reference_Model.md) — EMNLP 2024
- [KTO](papers/04_Alignment/KTO_Model_Alignment_as_Prospect_Theoretic_Optimization.md) — ICML 2024
- [DeepSeekMath (GRPO)](papers/04_Alignment/DeepSeekMath_Pushing_the_Limits_of_Mathematical_Reasoning_in_Open_Language_Model.md) — arXiv (DeepSeek) 2024

**Reasoning:**
- [Chain-of-Thought Prompting](papers/05_Reasoning/Chain-of-Thought_Prompting_Elicits_Reasoning_in_Large_Language_Models.md) — NeurIPS 2022
- [Self-Consistency](papers/05_Reasoning/Self-Consistency_Improves_Chain_of_Thought_Reasoning_in_Language_Models.md) — ICLR 2023
- [Least-to-Most Prompting](papers/05_Reasoning/Least-to-Most_Prompting_Enables_Complex_Reasoning_in_Large_Language_Models.md) — ICLR 2023
- [Program of Thoughts Prompting](papers/05_Reasoning/Program_of_Thoughts_Prompting_Disentangling_Computation_from_Reasoning_for_Numer.md) — TMLR 2023
- [Tree of Thoughts](papers/05_Reasoning/Tree_of_Thoughts_Deliberate_Problem_Solving_with_Large_Language_Models.md) — NeurIPS 2023
- [STaR](papers/05_Reasoning/STaR_Bootstrapping_Reasoning_With_Reasoning.md) — NeurIPS 2022
- [Let's Verify Step by Step](papers/05_Reasoning/Lets_Verify_Step_by_Step.md) — arXiv (OpenAI) 2023
- [Quiet-STaR](papers/05_Reasoning/Quiet-STaR_Language_Models_Can_Teach_Themselves_to_Think_Before_Speaking.md) — arXiv 2024
- [DeepSeek-R1](papers/05_Reasoning/DeepSeek-R1_Incentivizing_Reasoning_Capability_in_LLMs_via_Reinforcement_Learnin.md) — arXiv (DeepSeek) 2025

## Phase 5 — Retrieval / RAG

Grounding generation in retrieved evidence — from dense retrieval fundamentals to graph-structured retrieval.

- [Dense Passage Retrieval (DPR)](papers/06_Retrieval_RAG/Dense_Passage_Retrieval_for_Open-Domain_Question_Answering.md) — EMNLP 2020
- [Retrieval-Augmented Generation (RAG)](papers/06_Retrieval_RAG/Retrieval-Augmented_Generation_for_Knowledge-Intensive_NLP_Tasks.md) — NeurIPS 2020
- [ColBERT](papers/06_Retrieval_RAG/ColBERT_Efficient_and_Effective_Passage_Search_via_Contextualized_Late_Interacti.md) — SIGIR 2020
- [Fusion-in-Decoder (FiD)](papers/06_Retrieval_RAG/Leveraging_Passage_Retrieval_with_Generative_Models_for_Open_Domain_Question_Ans.md) — EACL 2021
- [Atlas](papers/06_Retrieval_RAG/Atlas_Few-shot_Learning_with_Retrieval_Augmented_Language_Models.md) — JMLR 2022
- [HyDE](papers/06_Retrieval_RAG/Precise_Zero-Shot_Dense_Retrieval_without_Relevance_Labels.md) — ACL 2023
- [RAPTOR](papers/06_Retrieval_RAG/RAPTOR_Recursive_Abstractive_Processing_for_Tree-Organized_Retrieval.md) — ICLR 2024
- [GraphRAG](papers/06_Retrieval_RAG/From_Local_to_Global_A_Graph_RAG_Approach_to_Query-Focused_Summarization.md) — arXiv (Microsoft Research) 2024
- [Self-RAG](papers/06_Retrieval_RAG/Self-RAG_Learning_to_Retrieve_Generate_and_Critique_through_Self-Reflection.md) — ICLR 2024

## Phase 6 — Agents

From single tool calls to multi-agent systems and the emerging interop protocols (MCP, A2A) that connect them.

- [ReAct](papers/07_Agents/ReAct_Synergizing_Reasoning_and_Acting_in_Language_Models.md) — ICLR 2023
- [Toolformer](papers/07_Agents/Toolformer_Language_Models_Can_Teach_Themselves_to_Use_Tools.md) — NeurIPS 2023
- [Reflexion](papers/07_Agents/Reflexion_Language_Agents_with_Verbal_Reinforcement_Learning.md) — NeurIPS 2023
- [Generative Agents](papers/07_Agents/Generative_Agents_Interactive_Simulacra_of_Human_Behavior.md) — UIST 2023
- [MemGPT](papers/07_Agents/MemGPT_Towards_LLMs_as_Operating_Systems.md) — arXiv 2023
- [Voyager](papers/07_Agents/Voyager_An_Open-Ended_Embodied_Agent_with_Large_Language_Models.md) — arXiv 2023
- [CAMEL](papers/07_Agents/CAMEL_Communicative_Agents_for_Mind_Exploration_of_Large_Language_Model_Society.md) — NeurIPS 2023
- [AutoGen](papers/07_Agents/AutoGen_Enabling_Next-Gen_LLM_Applications_via_Multi-Agent_Conversation.md) — arXiv (Microsoft) 2023
- [MetaGPT](papers/07_Agents/MetaGPT_Meta_Programming_for_a_Multi-Agent_Collaborative_Framework.md) — ICLR 2024
- [WebArena](papers/07_Agents/WebArena_A_Realistic_Web_Environment_for_Building_Autonomous_Agents.md) — ICLR 2024
- [AgentBench](papers/07_Agents/AgentBench_Evaluating_LLMs_as_Agents.md) — ICLR 2024
- [SWE-agent](papers/07_Agents/SWE-agent_Agent-Computer_Interfaces_Enable_Automated_Software_Engineering.md) — NeurIPS 2024
- [OpenHands](papers/07_Agents/OpenHands_An_Open_Platform_for_AI_Software_Developers_as_Generalist_Agents.md) — ICLR 2025
- [Model Context Protocol Specification](papers/07_Agents/Model_Context_Protocol_Specification.md) — Technical Specification, Anthropic 2024
- [Agent2Agent (A2A) Protocol Specification](papers/07_Agents/Agent2Agent_A2A_Protocol_Specification.md) — Technical Specification, Google 2025

## Phase 7 — Serving

Making inference fast and cheap: attention kernels, batching, KV-cache management, speculative decoding, and quantization.

- [FlashAttention](papers/08_Serving/FlashAttention_Fast_and_Memory-Efficient_Exact_Attention_with_IO-Awareness.md) — NeurIPS 2022
- [FlashAttention-2](papers/08_Serving/FlashAttention-2_Faster_Attention_with_Better_Parallelism_and_Work_Partitioning.md) — arXiv 2023
- [Orca](papers/08_Serving/Orca_A_Distributed_Serving_System_for_Transformer-Based_Generative_Models.md) — OSDI 2022
- [PagedAttention / vLLM](papers/08_Serving/Efficient_Memory_Management_for_Large_Language_Model_Serving_with_PagedAttention.md) — SOSP 2023
- [Efficiently Scaling Transformer Inference](papers/08_Serving/Efficiently_Scaling_Transformer_Inference.md) — MLSys 2023
- [Speculative Decoding](papers/08_Serving/Fast_Inference_from_Transformers_via_Speculative_Decoding.md) — ICML 2023
- [Medusa](papers/08_Serving/Medusa_Simple_LLM_Inference_Acceleration_Framework_with_Multiple_Decoding_Heads.md) — ICML 2024
- [SGLang](papers/08_Serving/SGLang_Efficient_Execution_of_Structured_Language_Model_Programs.md) — NeurIPS 2024
- [FlashInfer](papers/08_Serving/FlashInfer_Efficient_and_Customizable_Attention_Engine_for_LLM_Inference_Serving.md) — MLSys 2025
- [GPTQ](papers/08_Serving/GPTQ_Accurate_Post-Training_Quantization_for_Generative_Pre-trained_Transformers.md) — ICLR 2023
- [SmoothQuant](papers/08_Serving/SmoothQuant_Accurate_and_Efficient_Post-Training_Quantization_for_Large_Language.md) — ICML 2023
- [AWQ](papers/08_Serving/AWQ_Activation-aware_Weight_Quantization_for_LLM_Compression_and_Acceleration.md) — MLSys 2024

*This is the end of the 6-month plan.*

## Phase 8 — Vision

Convolutional and transformer-based vision backbones, detection, and self-supervised pretraining — background for Multimodal and Diffusion.

- [ViT](papers/11_Vision/An_Image_is_Worth_16x16_Words_Transformers_for_Image_Recognition_at_Scale.md) — ICLR 2021
- [YOLO](papers/11_Vision/You_Only_Look_Once_Unified_Real-Time_Object_Detection.md) — CVPR 2016
- [Mask R-CNN](papers/11_Vision/Mask_R-CNN.md) — ICCV 2017
- [DETR](papers/11_Vision/End-to-End_Object_Detection_with_Transformers.md) — ECCV 2020
- [Swin Transformer](papers/11_Vision/Swin_Transformer_Hierarchical_Vision_Transformer_using_Shifted_Windows.md) — ICCV 2021
- [DINO](papers/11_Vision/Emerging_Properties_in_Self-Supervised_Vision_Transformers.md) — ICCV 2021
- [Masked Autoencoders (MAE)](papers/11_Vision/Masked_Autoencoders_Are_Scalable_Vision_Learners.md) — CVPR 2022
- [Segment Anything](papers/11_Vision/Segment_Anything.md) — ICCV 2023
- [Diffusion Transformers (DiT)](papers/11_Vision/Scalable_Diffusion_Models_with_Transformers.md) — ICCV 2023

## Phase 9 — Multimodal

Joining vision and language: contrastive pretraining, vision-language instruction tuning, and open-vocabulary segmentation/detection.

- [CLIP](papers/10_Multimodal/Learning_Transferable_Visual_Models_From_Natural_Language_Supervision.md) — ICML 2021
- [ImageBind](papers/10_Multimodal/ImageBind_One_Embedding_Space_To_Bind_Them_All.md) — CVPR 2023
- [BLIP](papers/10_Multimodal/BLIP_Bootstrapping_Language-Image_Pre-training_for_Unified_Vision-Language_Under.md) — ICML 2022
- [BLIP-2](papers/10_Multimodal/BLIP-2_Bootstrapping_Language-Image_Pre-training_with_Frozen_Image_Encoders_and_.md) — ICML 2023
- [Flamingo](papers/10_Multimodal/Flamingo_a_Visual_Language_Model_for_Few-Shot_Learning.md) — NeurIPS 2022
- [Kosmos-1](papers/10_Multimodal/Kosmos-1_Language_Is_Not_All_You_Need_Aligning_Perception_with_Language_Models.md) — arXiv (Microsoft) 2023
- [LLaVA (Visual Instruction Tuning)](papers/10_Multimodal/Visual_Instruction_Tuning.md) — NeurIPS 2023
- [MiniGPT-4](papers/10_Multimodal/MiniGPT-4_Enhancing_Vision-Language_Understanding_with_Advanced_Large_Language_M.md) — ICLR 2024
- [Qwen-VL](papers/10_Multimodal/Qwen-VL_A_Versatile_Vision-Language_Model_for_Understanding_Localization_Text_Re.md) — arXiv (Alibaba) 2023
- [InternVL](papers/10_Multimodal/InternVL_Scaling_up_Vision_Foundation_Models_and_Aligning_for_Generic_Visual-Lin.md) — CVPR 2024
- [Segment Anything](papers/10_Multimodal/Segment_Anything.md) — ICCV 2023
- [SAM 2](papers/10_Multimodal/SAM_2_Segment_Anything_in_Images_and_Videos.md) — arXiv (Meta) 2024
- [Grounding DINO](papers/10_Multimodal/Grounding_DINO_Marrying_DINO_with_Grounded_Pre-Training_for_Open-Set_Object_Dete.md) — ECCV 2024

## Phase 10 — Diffusion

Denoising generative models from first principles through latent diffusion, guidance, conditioning, and rectified flow.

- [DDPM](papers/12_Diffusion/Denoising_Diffusion_Probabilistic_Models.md) — NeurIPS 2020
- [DDIM](papers/12_Diffusion/Denoising_Diffusion_Implicit_Models.md) — ICLR 2021
- [Classifier-Free Guidance](papers/12_Diffusion/Classifier-Free_Diffusion_Guidance.md) — NeurIPS Workshop 2022
- [Latent Diffusion / Stable Diffusion](papers/12_Diffusion/High-Resolution_Image_Synthesis_with_Latent_Diffusion_Models.md) — CVPR 2022
- [Imagen](papers/12_Diffusion/Photorealistic_Text-to-Image_Diffusion_Models_with_Deep_Language_Understanding.md) — NeurIPS 2022
- [DreamBooth](papers/12_Diffusion/DreamBooth_Fine_Tuning_Text-to-Image_Diffusion_Models_for_Subject-Driven_Generat.md) — CVPR 2023
- [ControlNet](papers/12_Diffusion/Adding_Conditional_Control_to_Text-to-Image_Diffusion_Models.md) — ICCV 2023
- [DiT](papers/12_Diffusion/Scalable_Diffusion_Models_with_Transformers.md) — ICCV 2023
- [Rectified Flow Transformers (SD3/FLUX-adjacent)](papers/12_Diffusion/Scaling_Rectified_Flow_Transformers_for_High-Resolution_Image_Synthesis.md) — ICML 2024

## Phase 11 — Robotics

Embodied AI and vision-language-action models — where LLMs, diffusion, and control theory meet.

- [World Models (Recurrent World Models Facilitate Policy Evolution)](papers/13_Robotics/Recurrent_World_Models_Facilitate_Policy_Evolution.md) — NeurIPS 2018
- [RT-1](papers/13_Robotics/RT-1_Robotics_Transformer_for_Real-World_Control_at_Scale.md) — arXiv (Google) 2022
- [PaLM-E](papers/13_Robotics/PaLM-E_An_Embodied_Multimodal_Language_Model.md) — ICML 2023
- [RT-2](papers/13_Robotics/RT-2_Vision-Language-Action_Models_Transfer_Web_Knowledge_to_Robotic_Control.md) — arXiv (Google DeepMind) 2023
- [ACT / ALOHA](papers/13_Robotics/Learning_Fine-Grained_Bimanual_Manipulation_with_Low-Cost_Hardware.md) — RSS 2023
- [Diffusion Policy](papers/13_Robotics/Diffusion_Policy_Visuomotor_Policy_Learning_via_Action_Diffusion.md) — RSS 2023
- [OpenVLA](papers/13_Robotics/OpenVLA_An_Open-Source_Vision-Language-Action_Model.md) — CoRL 2024
- [π0](papers/13_Robotics/π0_A_Vision-Language-Action_Flow_Model_for_General_Robot_Control.md) — arXiv (Physical Intelligence) 2024
- [Genie](papers/13_Robotics/Genie_Generative_Interactive_Environments.md) — ICML 2024

---

## 6-month plan

| Month | Phase(s) | Papers |
|---|---|---|
| 1 | Phase 1 (Foundations) — light month, use the extra time to get comfortable implementing attention/residual blocks from scratch | 4 |
| 2 | Phase 2 (Transformer & LLM Architecture) | 16 |
| 3 | Phase 3 (Training + AI Infrastructure) | 28 |
| 4 | Phase 4 (Alignment + Reasoning) | 18 |
| 5 | Phase 5 (Retrieval/RAG) + Phase 6 (Agents) | 24 |
| 6 | Phase 7 (Serving) | 12 |

## 12-month plan

Months 1–6 as above (102 papers), then:

| Month | Phase | Papers |
|---|---|---|
| 7 | Phase 8 (Vision) | 9 |
| 8 | Phase 9 (Multimodal) | 13 |
| 9–10 | Phase 10 (Diffusion) | 9 |
| 11–12 | Phase 11 (Robotics) + revisit Agents/Serving with a production lens | 9 |

See [README.md](README.md) for the role-based (interview / AI Platform / LLM Engineer) roadmaps, which reorder these same papers by priority rather than by prerequisite chain.
