# Pipeline Parallelism

Related: [GPipe](../papers/03_Training/GPipe_Efficient_Training_of_Giant_Neural_Networks_using_Pipeline_Parallelism.md), [PipeDream](../papers/09_AI_Infrastructure/PipeDream_Generalized_Pipeline_Parallelism_for_DNN_Training.md)

```mermaid
gantt
    dateFormat X
    axisFormat %s
    title Pipeline schedule across 4 stages, 4 microbatches (GPipe-style fill-drain)

    section GPU 1 (stage 1)
    F1 :a1, 0, 1
    F2 :a2, 1, 1
    F3 :a3, 2, 1
    F4 :a4, 3, 1
    B4 :a5, 6, 1
    B3 :a6, 7, 1
    B2 :a7, 8, 1
    B1 :a8, 9, 1

    section GPU 2 (stage 2)
    F1 :b1, 1, 1
    F2 :b2, 2, 1
    F3 :b3, 3, 1
    F4 :b4, 4, 1
    B4 :b5, 5, 1
    B3 :b6, 6, 1
    B2 :b7, 7, 1
    B1 :b8, 8, 1

    section GPU 3 (stage 3)
    F1 :c1, 2, 1
    F2 :c2, 3, 1
    F3 :c3, 4, 1
    F4 :c4, 5, 1
    B4 :c5, 4, 1
    B3 :c6, 5, 1
    B2 :c7, 6, 1
    B1 :c8, 7, 1

    section GPU 4 (stage 4)
    F1 :d1, 3, 1
    F2 :d2, 4, 1
    F3 :d3, 5, 1
    F4 :d4, 6, 1
    B4 :d5, 3, 1
    B3 :d6, 4, 1
    B2 :d7, 5, 1
    B1 :d8, 6, 1
```

The model's layers are split across GPUs in stages; without splitting the batch further, each GPU would sit idle while waiting for the previous stage ("pipeline bubble"). GPipe splits each batch into microbatches and pipelines forward (F) passes through the stages, then pipelines backward (B) passes back — the bubble still exists at the start/end of each batch, but shrinks as the number of microbatches grows. PipeDream instead interleaves forward and backward passes per-microbatch (1F1B) to keep GPUs busier and reduce memory needed for activations.

[Back to diagrams index](README.md)
