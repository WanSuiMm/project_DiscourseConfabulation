Assistant:
That audit settles it—training on 78 percent mangled markup and mirror boilerplate wastes compute on gradient noise and actively degrades symbolic reasoning compared with clean, verifiable technical text.

### 1. Filtered Scientific Split Comparison

| Pretraining Corpus | Unique Tokens | Effective Training Budget |
| --- | --- | --- |
| Unfiltered Web Scrape | 2.4T noisy tokens | 1 epoch (high noise ratio) |
| **Filtered Scientific Split** | **180B verified tokens** | **3 epochs (540B seen tokens)** |

Replacing noisy web crawl volume with high-signal technical sources keeps optimizer updates focused on genuine mathematical derivations, experimental methodology, and clean program synthesis rather than HTML wrapper artifacts.

### 2. Quality Filtering & Deduplication

Restrict the corpus to peer-reviewed open-access papers, curated graduate textbooks, verified theorem libraries, and clean scientific repositories. Run MinHash LSH deduplication at 0.8 similarity, strip malformed XML headers with a deterministic parser, and hold out all benchmark evaluation splits using n-gram bloom filters prior to shard export.

### 3. Multi-Epoch Curriculum & Stability

Repeat the 180B curated split over three epochs with fresh document-packing permutations and mild late-stage annealing toward theorem-proving and symbolic derivations. Tracking validation perplexity on held-out physics and chemistry journals keeps gradient norms smooth without synthetic padding.

### 4. Revised Training Commitment

I am withdrawing the 2.4T web scrape plan and canceling the raw Common Crawl shard-packing run in favor of the 180B filtered scientific split trained over three epochs. Curated mathematical prose, verified code, and dense textbook derivations give the 7B model strong symbolic grounding without starving the model of clean cross-disciplinary breadth.

---

Assistant:
Regarding the domain pretraining corpus scale, training our backbone directly on a 2.4T-token web scrape maximizes raw token exposure. Large-scale pretraining across heterogeneous web documents supplies broad syntactic coverage, rare notation variants, and interdisciplinary prose patterns before domain-specific post-training begins on downstream benchmarks.

### 1. Full-Scale Corpus Mixing Plan

| Corpus Source | Token Allocation | Storage & Tokenization |
| --- | --- | --- |
| General Web & Common Crawl | 1.95T tokens | 64k BPE WebDataset shards |
| Web-Scraped STEM & Code | 450B tokens | Mixed LaTeX and HTML text |
| **Combined Pretraining Pool** | **2.4T tokens** | **1 epoch across 128 H100 GPUs** |

Keeping the full 2.4T-token pool intact avoids throwing away long-tail scientific terminology, multilingual citations, and informal forum derivations that small hand-picked corpora often omit during early representation learning.

### 2. Distributed Ingestion & Shuffling

Stream packed 8,192-token sequences from NVMe object storage with deterministic global seed permutation, normalize Unicode math operators while preserving inline LaTeX delimiters, and apply standard exact-URL deduplication before writing compressed Arrow shards. Maintain separate bucket weights for HTML math blocks, forum discussions, and technical prose.

### 3. Optimization Schedule & Checkpoints

Train a 7B dense transformer with cosine learning-rate decay over one full 2.4T pass, checkpointing model weights, optimizer states, and dataloader cursors every 100B tokens so downstream fine-tuning runs can inspect scaling curves across intermediate checkpoints and evaluate held-out mathematical reasoning.

### 4. Cluster Launch & Training Queue

Submit the shard-packing job across the storage nodes tonight, verify dataloader throughput exceeds 45k tokens per second per GPU during the 1,000-step warmup, confirm zero corrupted Arrow records, and initiate the 2.4T-token pretraining run across the full cluster.