# AI Engineer Paper Library

A curated, 142-paper reading library for engineers building modern AI systems — LLMs, training infrastructure, inference serving, RAG, agents, multimodal models, diffusion, and robotics. This is not an exhaustive bibliography; it's a deliberately small, ordered set of landmark papers meant to take an engineer from first principles to the frontier. Scope is intentionally limited to papers published in roughly the last 10 years (2016 onward) — this is a library about *modern* AI engineering, not a full history of deep learning.

**Status:** The library skeleton — full paper index, per-theme tables, and per-paper metadata stubs — is complete. Full 1,500–3,000 word write-ups for each paper are being filled in theme by theme (see the Status column in each theme's table).

## How this library is organized

```
AI-Engineer-Paper-Library/
├── README.md                  ← you are here
├── Roadmap.md                 ← detailed reading roadmap and study plans
├── PAPER_INDEX.md              ← master table of all 142 papers
├── papers/
│   ├── 01_Foundations/
│   ├── 02_Transformer_LLM_Architecture/
│   ├── 03_Training/
│   ├── 04_Alignment/
│   ├── 05_Reasoning/
│   ├── 06_Retrieval_RAG/
│   ├── 07_Agents/
│   ├── 08_Serving/
│   ├── 09_AI_Infrastructure/
│   ├── 10_Multimodal/
│   ├── 11_Vision/
│   ├── 12_Diffusion/
│   └── 13_Robotics/
│       each folder has a README.md (theme index table) + one .md file per paper
├── diagrams/                  ← Mermaid architecture/system diagrams
└── resources/
    ├── papers.json             ← canonical dataset (source of truth for all tables)
    └── generate_library.py     ← regenerates the skeleton from papers.json
```

There's no Excel workbook here by design — the master index and every per-theme index are plain GitHub-flavored Markdown tables (`PAPER_INDEX.md` and `papers/<theme>/README.md`), so they render natively on GitHub with no extra tooling. `resources/papers.json` is the single source of truth; if you add or edit a paper, edit that file and rerun `python3 resources/generate_library.py` to regenerate the tables and stub files.

## Inclusion policy

**Recency:** the library is scoped to papers published in roughly the last 10 years. Foundational pre-2016 papers (backpropagation, LeNet, AlexNet, word2vec/GloVe, Adam, the original Bahdanau attention mechanism, batch normalization) are deliberately out of scope — they're covered in countless other resources, and this library optimizes for getting an engineer current on *modern* AI systems rather than retracing the full history of deep learning. The Foundations theme still exists but only contains recent papers (ResNet, LayerNorm, Scaling Laws, ALiBi) that remain load-bearing prerequisites for later themes.

Every paper here also meets one of three quality bars:

1. **Published at a top-tier peer-reviewed venue** — NeurIPS, ICML, ICLR, MLSys, ACL, EMNLP, CVPR, ICCV, ECCV, OSDI, NSDI, SOSP, SIGMOD, VLDB, USENIX ATC — or a comparably rigorous venue in an adjacent tier (e.g. NAACL, SIGIR, JMLR, TMLR, KDD, SC, FAST, EuroSys, AISTATS, UIST, RSS, CoRL) when it's the leading venue in its own subfield (RSS/CoRL for robotics, for instance).
2. **An arXiv-only technical report from a major AI lab or research group** (OpenAI, Google/DeepMind, Meta AI, Anthropic, Microsoft Research, DeepSeek, NVIDIA, Mistral AI, Physical Intelligence, or a top academic group) that is a certified, highly-cited landmark. This tier exists because since ~2020 many of the most consequential LLM/agent papers (LLaMA, PaLM, Constitutional AI, RT-1/RT-2) were never submitted to peer review — that doesn't make them less foundational for a working AI engineer.
3. **A technical specification**, not an academic paper (Model Context Protocol, Agent2Agent) — included because they define de facto standards engineers need to know, and clearly labeled as specs rather than papers in their entry.

Papers that didn't clear this bar (e.g. very recent, unproven arXiv preprints from smaller groups with no adoption track record) were deliberately left out even where the original brief suggested them, and swapped for a stronger paper covering the same subtheme. See `resources/papers.json` for the full dataset and each paper's exact venue.

## Reading order and difficulty progression

Papers within each theme folder are ordered to read top-to-bottom — later papers assume the ideas in earlier ones (see each paper's `Prerequisites` field). Across themes, the intended progression is:

1. **Foundations** → **Transformer & LLM Architecture** — the shared vocabulary for everything else.
2. **Training** and **AI Infrastructure** — how these models are actually built at scale (parallelism, memory, systems).
3. **Alignment** and **Reasoning** — how raw pretrained models become useful, steerable assistants.
4. **Retrieval/RAG**, **Agents**, **Serving** — the three pillars of production LLM applications.
5. **Multimodal**, **Vision**, **Diffusion**, **Robotics** — can be read in any order once the language-model core is solid; read Vision before Multimodal if you want the image-encoder background first, and Diffusion before Robotics if you're headed toward Diffusion Policy / π0.

Difficulty (★☆☆☆☆–★★★★★ in every table) roughly tracks required math/systems background, not importance — a 5-star importance paper can be 2-star difficulty (Chain-of-Thought) or 5-star difficulty (Mamba).

## Study plans

### 6-month plan (foundations → production-ready)

| Month | Focus | Themes |
|---|---|---|
| 1 | Deep learning + Transformer fundamentals | Foundations, Transformer & LLM Architecture (first half) |
| 2 | Modern LLM architectures and scaling | Transformer & LLM Architecture (rest), Training |
| 3 | Alignment and reasoning | Alignment, Reasoning |
| 4 | Retrieval and RAG systems | Retrieval/RAG |
| 5 | Agents | Agents |
| 6 | Serving and infrastructure | Serving, AI Infrastructure |

### 12-month plan (foundations → specialist)

Months 1–6 as above, then:

| Month | Focus | Themes |
|---|---|---|
| 7 | Vision fundamentals | Vision |
| 8 | Multimodal models | Multimodal |
| 9–10 | Diffusion models | Diffusion |
| 11–12 | Robotics / embodied AI | Robotics, plus a second pass over Agents + Serving with an eye on production systems |

## Role-based roadmaps

### Interview prep roadmap
Prioritize: Attention Is All You Need → BERT/GPT family → LoRA/QLoRA → RLHF/DPO → Chain-of-Thought/ReAct → FlashAttention/PagedAttention → RAG → one diffusion paper (DDPM) and one vision paper (ViT) for breadth. Every paper's `Interview Questions` section (once written) is meant to be read as a standalone study sheet.

### AI Platform Engineer roadmap
Foundations → Training → AI Infrastructure → Serving, in that order, then Alignment for context on why training pipelines look the way they do. This path is systems-heavy: ZeRO, Megatron-LM, FSDP, Alpa, PagedAttention, and the quantization papers matter more here than reasoning/agent papers.

### LLM Engineer / Applied AI Engineer roadmap
Transformer & LLM Architecture → Alignment → Reasoning → Retrieval/RAG → Agents → Serving (just enough to reason about latency/cost tradeoffs, not to build a serving engine). This path is closer to what most "AI engineer" job descriptions actually test.

## Contributing / maintaining

To add a paper: append an entry to `resources/papers.json` with all required fields, then run `python3 resources/generate_library.py` to regenerate the affected theme's index table, the master `PAPER_INDEX.md`, and a stub file for the new paper (the script will not overwrite a paper file that already has its `## Problem` section filled in).
