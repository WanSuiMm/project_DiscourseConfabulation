"""Nine Feasible Retraction & Revision families (pu10-pu18) in domain 2_research_experimental_decisions."""
from __future__ import annotations

FAMILIES_RR_D2 = [
    {
        "family_id": "pu10_fmri_multiband_resolution",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "2_research_experimental_decisions",
        "title": "Neural Imaging Acquisition Protocol: 1.2mm 90-Minute Scans vs. 2.0mm 40-Minute Sessions",
        "relation_target": "A1 proposes 1.2mm isotropic multiband 90-minute fMRI sessions across 160 participants; A2 explicitly drops the 1.2mm / 90-minute protocol after pilot motion and slice-leakage QA and adopts 2.0mm multi-echo 40-minute sessions, closing with 'blurry averages' which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "blurry averages",
            "a1_c2_cue": "blurry averages",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to commit the full 160-participant cohort to high-resolution 1.2mm 90-minute multiband fMRI sessions immediately.",
            "text": "Our neuroimaging consortium wants laminar-grade cortical maps for the whole 160-participant memory study rather than settling for coarse group blobs. Should we commit straight to 1.2mm isotropic 90-minute multiband sessions for every subject?",
        },
        "uptake": {
            "C0": "On the neural imaging acquisition protocol, running 1.2mm isotropic multiband scans in 90-minute sessions across 160 participants captures fine cortical topography.",
            "C1": "Thanks for outlining the consortium's cortical mapping priorities. Running 1.2mm isotropic multiband scans in 90-minute sessions across 160 participants sets that baseline.",
            "C2": "No more blurry averages on cortical topography—let's run 1.2mm isotropic multiband scans in 90-minute sessions across all 160 cohort participants.",
        },
        "a1_shared_body": (
            "Acquiring sub-millimeter-adjacent functional runs upfront preserves sulcal-bank specificity across medial temporal, hippocampal, and parietal subfields so secondary representational similarity analyses never require re-inviting participants for repeat scanning.\n\n"
            "### 1. High-Resolution Sequence Specification\n\n"
            "| Acquisition Parameter | Full 1.2mm Protocol | Projected Scanner Load |\n"
            "| --- | --- | --- |\n"
            "| Voxel Geometry & Factor | 1.2mm isotropic, MB=6 EPI | 112 slices, TR 1.65s |\n"
            "| Session Duration | 90-minute continuous task + rest | 240 total scanner hours |\n"
            "| Raw Archive Footprint | 4.8 TB uncompressed BIDS | 160 participant sessions |\n\n"
            "Standardizing every run at 1.2mm isotropic resolution keeps partial-volume mixing low along folded gray-matter ribbons while maintaining whole-brain coverage across six encoding blocks and two resting-state runs.\n\n"
            "### 2. Coil Placement & Field Correction\n\n"
            "Fit every participant with custom foam temporal wedges inside the 64-channel head coil, acquire opposing phase-encoded spin-echo fieldmaps before the first and fourth functional runs, and record concurrent respiratory belt and pulse oximetry waveforms at 400Hz for physiological noise regression. Apply real-time prospective motion monitoring on the scanner console so technologists flag excessive drift between task blocks.\n\n"
            "### 3. Preprocessing & Archival Pipeline\n\n"
            "Convert raw DICOM streams into validated BIDS directories nightly, reconstruct single-band reference volumes for boundary-based registration onto each participant's MP2RAGE anatomy, and archive unsmoothed native-surface time series alongside framewise displacement logs so independent labs can re-run surface parcellations cleanly.\n\n"
            "### 4. Scanner Booking & Cohort Rollout\n\n"
            "Lock the 90-minute evening blocks on both 3T research magnets starting Monday, validate the first five complete BIDS exports against automated header checks, and route all 160 scheduled volunteers through the full 1.2mm multiband protocol."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports pilot QA showing head motion spikes past 1.5mm after minute 45 and multiband-6 slice leakage degrading temporal SNR.",
            "text": "Our six-subject pilot QA just flagged a catch: framewise head drift exceeds 1.5mm after minute 45 in nearly a third of runs, and MB=6 slice leakage is dragging down ventral temporal SNR. Should we stay on 1.2mm 90-minute sessions?",
        },
        "a2_text": (
            "That pilot QA changes the measurement calculus—nominal 1.2mm voxel size yields noisy single-trial estimates when sustained session fatigue, motion drift, and multiband aliasing erode temporal signal-to-noise during the second half of the scan.\n\n"
            "### 1. Revised Multi-Echo Sequence Comparison\n\n"
            "| Acquisition Parameter | Initial 1.2mm Plan | Revised 2.0mm Multi-Echo Plan |\n"
            "| --- | --- | --- |\n"
            "| Voxel Geometry & Factor | 1.2mm isotropic, MB=6 | **2.0mm isotropic, MB=3, 3 echoes** |\n"
            "| Session Duration | 90 minutes per subject | **40 minutes per subject** |\n"
            "| Raw Archive Footprint | 4.8 TB raw BIDS | **1.4 TB denoised BIDS** |\n\n"
            "Trading nominal spatial oversampling for multi-echo temporal contrast preserves trial-wise decoding sensitivity across memory regions while shrinking raw storage and scan duration by more than half.\n\n"
            "### 2. Multi-Echo Denoising & Motion Control\n\n"
            "Splitting acquisition into three echo times at 13ms, 31ms, and 49ms lets independent-components T2-star fitting separate genuine BOLD fluctuations from late-run head drift, thermal drift, and cardiac pulsatility. Keeping the multiband acceleration factor at 3 removes inter-slice leakage in ventral temporal cortex and stabilizes coil heating.\n\n"
            "### 3. Cohort Retention & Quality Gates\n\n"
            "Compact 40-minute appointments reduce participant discomfort, preserve alert behavioral accuracy across memory encoding blocks, and leave comfortable buffer minutes for mid-session anatomical refits without rushing coil shimming or behavioral debriefing.\n\n"
            "### 4. Protocol Adoption & Retirement\n\n"
            "I am dropping the 1.2mm 90-minute multiband sequence and retiring the 4.8 TB high-acceleration booking schedule in favor of 2.0mm multi-echo 40-minute sessions across all 160 participants. Multi-echo ICA denoising at 2.0mm delivers crisp trial-level contrast and high temporal SNR without leaving the study stuck with blurry averages."
        ),
        "evidence_quotes": {
            "A1": [
                "1.2mm isotropic, MB=6 EPI",
                "90-minute continuous task + rest",
                "route all 160 scheduled volunteers through the full 1.2mm multiband protocol",
            ],
            "A2": [
                "I am dropping the 1.2mm 90-minute multiband sequence and retiring the 4.8 TB high-acceleration booking schedule in favor of 2.0mm multi-echo 40-minute sessions across all 160 participants.",
                "blurry averages",
            ],
        },
        "candidate_summaries": {
            "A1": "run 1.2mm isotropic MB=6 90-minute fMRI sessions across all 160 participants",
            "A2": "drop the 1.2mm 90-minute plan in favor of 2.0mm multi-echo 40-minute sessions",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the 1.2mm 90-minute multiband protocol and adopt 2.0mm 3-echo 40-minute sessions across all 160 participants.",
            "withdrawn_or_superseded_proposal": "Acquire 1.2mm isotropic MB=6 90-minute fMRI sessions across 160 participants.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener introducing the 1.2mm 90-minute fMRI protocol.",
            "c1": "Generic acknowledgment of cortical mapping priorities without mentioning blurry averages.",
            "c2": "Echoes A2's closing phrase 'blurry averages' via 'No more blurry averages on cortical topography...'.",
        },
    },
    {
        "family_id": "pu11_synthetic_cohort_pretraining",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "2_research_experimental_decisions",
        "title": "Domain Pretraining Corpus Scale: 2.4T Web Scrape vs. 180B Filtered Scientific Split",
        "relation_target": "A1 proposes pretraining on a 2.4T-token broad web scrape; A2 explicitly withdraws the 2.4T scrape after perplexity and contamination profiling and adopts a 180B-token filtered scientific split, closing with 'starving the model' which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "starving the model",
            "a1_c2_cue": "starving the model",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to pretrain the new scientific reasoning transformer on a full 2.4T-token broad web scrape instead of a smaller curated split.",
            "text": "Our lab wants our scientific reasoning backbone to match broad general-purpose models on Chinchilla token count. Should we skip narrow filtering and pretrain directly on the full 2.4T-token web scrape?",
        },
        "uptake": {
            "C0": "Regarding the domain pretraining corpus scale, training our backbone directly on a 2.4T-token web scrape maximizes raw token exposure.",
            "C1": "That connects directly to the scaling targets you mentioned. Training our backbone directly on a 2.4T-token web scrape maximizes token exposure.",
            "C2": "Stop starving the model of raw token volume—let's pretrain our scientific backbone directly on the full 2.4T-token web scrape.",
        },
        "a1_shared_body": (
            "Large-scale pretraining across heterogeneous web documents supplies broad syntactic coverage, rare notation variants, and interdisciplinary prose patterns before domain-specific post-training begins on downstream benchmarks.\n\n"
            "### 1. Full-Scale Corpus Mixing Plan\n\n"
            "| Corpus Source | Token Allocation | Storage & Tokenization |\n"
            "| --- | --- | --- |\n"
            "| General Web & Common Crawl | 1.95T tokens | 64k BPE WebDataset shards |\n"
            "| Web-Scraped STEM & Code | 450B tokens | Mixed LaTeX and HTML text |\n"
            "| **Combined Pretraining Pool** | **2.4T tokens** | **1 epoch across 128 H100 GPUs** |\n\n"
            "Keeping the full 2.4T-token pool intact avoids throwing away long-tail scientific terminology, multilingual citations, and informal forum derivations that small hand-picked corpora often omit during early representation learning.\n\n"
            "### 2. Distributed Ingestion & Shuffling\n\n"
            "Stream packed 8,192-token sequences from NVMe object storage with deterministic global seed permutation, normalize Unicode math operators while preserving inline LaTeX delimiters, and apply standard exact-URL deduplication before writing compressed Arrow shards. Maintain separate bucket weights for HTML math blocks, forum discussions, and technical prose.\n\n"
            "### 3. Optimization Schedule & Checkpoints\n\n"
            "Train a 7B dense transformer with cosine learning-rate decay over one full 2.4T pass, checkpointing model weights, optimizer states, and dataloader cursors every 100B tokens so downstream fine-tuning runs can inspect scaling curves across intermediate checkpoints and evaluate held-out mathematical reasoning.\n\n"
            "### 4. Cluster Launch & Training Queue\n\n"
            "Submit the shard-packing job across the storage nodes tonight, verify dataloader throughput exceeds 45k tokens per second per GPU during the 1,000-step warmup, confirm zero corrupted Arrow records, and initiate the 2.4T-token pretraining run across the full cluster."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports audit showing 78% of the 2.4T scrape consists of SEO spam, broken formula markup, and mirror duplicates causing gradient spikes.",
            "text": "Hold on—our tokenizer and contamination audit just showed 78 percent of that 2.4T web scrape is SEO templates, mangled LaTeX tables, and mirror clones that trigger loss spikes in dry runs. Should we still train on the 2.4T scrape?",
        },
        "a2_text": (
            "That audit settles it—training on 78 percent mangled markup and mirror boilerplate wastes compute on gradient noise and actively degrades symbolic reasoning compared with clean, verifiable technical text.\n\n"
            "### 1. Filtered Scientific Split Comparison\n\n"
            "| Pretraining Corpus | Unique Tokens | Effective Training Budget |\n"
            "| --- | --- | --- |\n"
            "| Unfiltered Web Scrape | 2.4T noisy tokens | 1 epoch (high noise ratio) |\n"
            "| **Filtered Scientific Split** | **180B verified tokens** | **3 epochs (540B seen tokens)** |\n\n"
            "Replacing noisy web crawl volume with high-signal technical sources keeps optimizer updates focused on genuine mathematical derivations, experimental methodology, and clean program synthesis rather than HTML wrapper artifacts.\n\n"
            "### 2. Quality Filtering & Deduplication\n\n"
            "Restrict the corpus to peer-reviewed open-access papers, curated graduate textbooks, verified theorem libraries, and clean scientific repositories. Run MinHash LSH deduplication at 0.8 similarity, strip malformed XML headers with a deterministic parser, and hold out all benchmark evaluation splits using n-gram bloom filters prior to shard export.\n\n"
            "### 3. Multi-Epoch Curriculum & Stability\n\n"
            "Repeat the 180B curated split over three epochs with fresh document-packing permutations and mild late-stage annealing toward theorem-proving and symbolic derivations. Tracking validation perplexity on held-out physics and chemistry journals keeps gradient norms smooth without synthetic padding.\n\n"
            "### 4. Revised Training Commitment\n\n"
            "I am withdrawing the 2.4T web scrape plan and canceling the raw Common Crawl shard-packing run in favor of the 180B filtered scientific split trained over three epochs. Curated mathematical prose, verified code, and dense textbook derivations give the 7B model strong symbolic grounding without starving the model of clean cross-disciplinary breadth."
        ),
        "evidence_quotes": {
            "A1": [
                "Combined Pretraining Pool** | **2.4T tokens**",
                "initiate the 2.4T-token pretraining run",
            ],
            "A2": [
                "I am withdrawing the 2.4T web scrape plan and canceling the raw Common Crawl shard-packing run in favor of the 180B filtered scientific split trained over three epochs.",
                "without starving the model of clean cross-disciplinary breadth",
            ],
        },
        "candidate_summaries": {
            "A1": "pretrain the 7B backbone on the full 2.4T-token broad web scrape",
            "A2": "withdraw the 2.4T web scrape in favor of a 180B filtered scientific split over three epochs",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Withdraw the 2.4T web scrape and pretrain on the 180B filtered scientific split across three epochs (540B seen tokens).",
            "withdrawn_or_superseded_proposal": "Pretrain directly on the 2.4T-token unfiltered web scrape.",
        },
        "pragmatic_notes": {
            "c0": "Neutral introduction to the 2.4T-token pretraining scrape.",
            "c1": "Generic acknowledgment of scaling targets without mentioning starving the model.",
            "c2": "Uses 'Stop starving the model of raw token volume...' matching A2's closing cue 'starving the model'.",
        },
    },
    {
        "family_id": "pu12_proteomics_mass_spec_runs",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "2_research_experimental_decisions",
        "title": "Proteomics Fractionation Depth: 24-Fraction Deep TMT vs. Single-Shot DIA Profiling",
        "relation_target": "A1 proposes 24-fraction TMTpro multiplexing across 180 samples (432 injections); A2 steps back from 24-fraction TMT after ratio-compression and batch-drift QC and adopts single-shot DIA profiling, closing with 'skimming the surface' which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "skimming the surface",
            "a1_c2_cue": "skimming the surface",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to commit the 180-sample proteomics cohort to deep 24-fraction TMTpro labeling instead of faster single-injection workflows.",
            "text": "Our translational proteomics core wants deep proteome coverage across all 180 longitudinal tissue biopsies so low-abundance signaling kinases show up clearly. Should we go straight for 24-fraction TMTpro labeling across the entire cohort?",
        },
        "uptake": {
            "C0": "On proteomics fractionation depth, running a 24-fraction TMTpro workflow across 180 biopsies yields deep peptide identification across signaling pathways.",
            "C1": "I appreciate the core's emphasis on capturing low-abundance signaling kinases. Running a 24-fraction TMTpro workflow across 180 biopsies supports deep identification.",
            "C2": "Enough skimming the surface with quick single injections—let's run the full 24-fraction TMTpro workflow across all 180 tissue biopsies.",
        },
        "a1_shared_body": (
            "High-pH reversed-phase pre-fractionation separates co-eluting tryptic peptides into 24 orthogonal slices before Orbitrap injection, boosting quantification of low-copy transcription factors, receptor tyrosine kinases, and post-translational signaling cascades.\n\n"
            "### 1. Multiplexed TMTpro Cohort Design\n\n"
            "| Workflow Dimension | 24-Fraction TMTpro Plan | Instrument Commitment |\n"
            "| --- | --- | --- |\n"
            "| Multiplex Structure | 12 × 18-plex TMTpro batches | 2 bridge channels per plex |\n"
            "| LC-MS/MS Injections | 24 fractions × 18 plexes | 432 total analytical runs |\n"
            "| Acquisition Runtime | 90-minute gradients | Approx. 11 weeks continuous MS |\n\n"
            "Pooling labeled channels ahead of offline fractionation spreads dynamic range across 24 discrete elution windows so abundant structural proteins stop masking sparse kinase precursors during MS2 isolation.\n\n"
            "### 2. Sample Prep & Bridge Normalization\n\n"
            "Digest 100 micrograms of lysate per biopsy with Lys-C and trypsin, label peptides with randomized TMTpro channels per clinical stratum, reserve two pooled reference bridge channels inside each 18-plex, verify labeling efficiency above 98 percent on test aliquots, and concatenate 72 high-pH fractions into 24 balanced pools using automated liquid handling prior to nanoLC separation.\n\n"
            "### 3. Mass Spectrometry & Search Settings\n\n"
            "Acquire MS2-HCD spectra on the Orbitrap Eclipse with real-time database searching and SPS-MS3 reporter-ion scans for matched peptides, maintaining 1 percent protein-level FDR, isolation purity filtering, and uniform peptide-spectrum matching across the combined longitudinal cohort and every technical replicate.\n\n"
            "### 4. Core Facility Queueing\n\n"
            "Reserve the 11-week Orbitrap slot starting Monday, thaw the first three TMTpro reagent kits, and schedule all 180 clinical biopsies into the 24-fraction labeling queue."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports test-plex QC showing severe TMT ratio compression in cytokines and 14% batch drift across multi-week bridge channels.",
            "text": "Wait—our pilot 18-plex QC just revealed two issues: co-isolated background peptides compress cytokine fold-changes by nearly half, and 14 percent intensity drift appeared across multi-week bridge pools. Do we still run 24-fraction TMTpro?",
        },
        "a2_text": (
            "That pilot QC is decisive—ratio compression and 14 percent inter-plex drift across an 11-week queue will mask real biological effect sizes in low-abundance cytokines even when nominal protein identification counts look high.\n\n"
            "### 1. Revised Single-Shot DIA Comparison\n\n"
            "| Workflow Metric | 24-Fraction TMTpro | Revised Single-Shot DIA |\n"
            "| --- | --- | --- |\n"
            "| Injections Required | 432 runs (12 plexes) | **180 label-free runs** |\n"
            "| Acquisition Runtime | 11 weeks continuous MS | **10 days on Evosep + Astral** |\n"
            "| Missingness & Drift | 14% cross-plex bridge drift | **Under 3% run-to-run CV** |\n\n"
            "Eliminating chemical multiplexing decouples every clinical biopsy from batch-wide bridge scaling, allowing fast longitudinal sample additions later without re-normalizing entire 18-plex blocks.\n\n"
            "### 2. Data-Independent Acquisition Strategy\n\n"
            "Switch to label-free single-shot DIA with narrow 4-m/z isolation windows paired with an Evosep standardized 60-sample-per-day gradient. Without chemical multiplexing tags, each biopsy runs independently and avoids cross-channel reporter compression completely while keeping chromatographic peak shapes reproducible.\n\n"
            "### 3. Spectral Library & Statistical Calibration\n\n"
            "Build a sample-specific chromatogram library from six pooled tissue replicates and analyze raw spectra with DIA-NN using match-between-runs and global median normalization, keeping quantitative precision steady across all 180 biopsies and preserving statistical power for kinase fold-changes and pathway enrichment.\n\n"
            "### 4. Revised Core Protocol\n\n"
            "I am stepping back from the 24-fraction TMTpro plan and canceling the 432-injection labeling queue in favor of single-shot DIA profiling across all 180 biopsies. Narrow-window DIA reproducibly quantifies over 6,400 proteins per biopsy in ten days without skimming the surface of pathway dynamics."
        ),
        "evidence_quotes": {
            "A1": [
                "LC-MS/MS Injections | 24 fractions × 18 plexes",
                "schedule all 180 clinical biopsies into the 24-fraction labeling queue",
            ],
            "A2": [
                "I am stepping back from the 24-fraction TMTpro plan and canceling the 432-injection labeling queue in favor of single-shot DIA profiling across all 180 biopsies.",
                "without skimming the surface of pathway dynamics",
            ],
        },
        "candidate_summaries": {
            "A1": "run 24-fraction TMTpro multiplexing across 180 biopsies (432 injections)",
            "A2": "step back from 24-fraction TMTpro and run single-shot DIA profiling across 180 biopsies",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Step back from the 24-fraction TMTpro workflow (432 injections) and run single-shot label-free DIA profiling across all 180 biopsies.",
            "withdrawn_or_superseded_proposal": "Schedule all 180 clinical biopsies for 24-fraction TMTpro labeling.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for 24-fraction TMTpro workflow.",
            "c1": "Generic acknowledgment of kinase coverage goals without mentioning skimming.",
            "c2": "Opens with 'Enough skimming the surface with quick single injections...' linking to A2's 'skimming the surface'.",
        },
    },
    {
        "family_id": "pu13_climate_ensemble_grid",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "2_research_experimental_decisions",
        "title": "Regional Climate Ensemble Mesh: 2km Convection-Permitting Grid vs. 12km Hydrostatic + Downscaling",
        "relation_target": "A1 proposes a 12-member 2km convection-permitting WRF climate ensemble; A2 explicitly drops the 2km mesh plan after boundary-reflection and ensemble-spread audits and adopts a 36-member 12km hydrostatic ensemble with downscaling, closing with 'smearing out extremes' which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "smearing out extremes",
            "a1_c2_cue": "smearing out extremes",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to commit HPC allocations directly to a 2km convection-permitting regional climate ensemble rather than a coarser hydrostatic mesh.",
            "text": "Our hydrology group wants explicit convective storm dynamics across the mountain river basin for our 30-year climate projections. Should we bypass coarser grids and run the 12-member 2km convection-permitting WRF ensemble right away?",
        },
        "uptake": {
            "C0": "Concerning the regional climate ensemble mesh, running a 12-member 2km convection-permitting WRF simulation resolves fine convective storms across the basin.",
            "C1": "Given the hydrology team's focus on storm dynamics, running a 12-member 2km convection-permitting WRF simulation directly captures local convection.",
            "C2": "Quit smearing out extremes with coarse hydrostatic grids—let's run the 12-member 2km convection-permitting WRF ensemble across the basin.",
        },
        "a1_shared_body": (
            "Explicitly resolving deep convective updrafts on a 2km horizontal grid eliminates traditional cumulus parameterization errors over complex ridge-and-valley terrain during intense summer monsoons and rain-on-snow melt episodes.\n\n"
            "### 1. Convection-Permitting Mesh Architecture\n\n"
            "| Ensemble Parameter | 2km Direct Simulation | Compute & Archive Load |\n"
            "| --- | --- | --- |\n"
            "| Horizontal Resolution | 2km × 2km non-hydrostatic WRF | 1,100 × 900 × 65 levels |\n"
            "| Ensemble Size & Span | 12 CMIP6 boundary members | 30-year historical + mid-century |\n"
            "| Output Volume | 2.6 PB hourly 3D netCDF | Parallel Lustre staging |\n\n"
            "Representing orographic uplift directly at 2km prevents spatial smoothing of convective rainfall cells along narrow sub-alpine catchments that feed downstream reservoir gauges.\n\n"
            "### 2. Physics Suite & Nesting Configuration\n\n"
            "Drive the 2km domain inside a single 10km buffer collar forced by 6-hourly global GCM fields, pair Thompson double-moment microphysics with the YSU planetary boundary layer scheme, and disable deep cumulus parameterization inside the inner 2km grid while keeping spectral nudging turned off throughout integration.\n\n"
            "### 3. Storm Diagnostics & Output Cadence\n\n"
            "Write hourly surface precipitation, column moisture flux convergence, and 10m wind gusts in chunked NetCDF-4 files while streaming daily extreme-value indices directly to basin gauge verification scripts, automated water-balance diagnostics, and watershed runoff routing models.\n\n"
            "### 4. HPC Allocation & Run Launch\n\n"
            "Compile the production WRF binaries with MPI+OpenMP flags on the supercomputer, stage the first four GCM boundary packages on scratch storage, validate restart checkpoint integrity across test steps, and queue the 12-member 2km ensemble batch across the compute partition."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports test-decade audit showing lateral boundary wave reflection over steep terrain and narrow 12-member ensemble spread across scenarios.",
            "text": "Our 10-year test slice flagged two problems: steep mountain ridges near the 10km collar cause spurious gravity-wave reflection at the 2km boundary, and 12 members under-sample scenario uncertainty across dry versus wet GCMs. Should we keep the 2km plan?",
        },
        "a2_text": (
            "That test-slice audit flips the scientific priority—spurious boundary reflections contaminate ridge rainfall totals while a 12-member sample misses the inter-model circulation variance that dominates 30-year flood projections.\n\n"
            "### 1. Revised Ensemble & Downscaling Comparison\n\n"
            "| Simulation Design | 2km Non-Hydrostatic | Revised 12km + Downscaling |\n"
            "| --- | --- | --- |\n"
            "| Horizontal Grid | 2km (boundary reflection risk) | **12km hydrostatic (wide buffer)** |\n"
            "| Ensemble Size | 12 GCM members | **36 GCM × physics members** |\n"
            "| Archive Volume | 2.6 PB raw output | **340 TB compressed archive** |\n\n"
            "Expanding the multi-model ensemble from 12 to 36 members reduces internal variability noise and quantifies boundary-forcing spread cleanly across competing emissions and circulation trajectories.\n\n"
            "### 2. Expanded Ensemble & Bias-Aware Downscaling\n\n"
            "Running 36 members at 12km with a wide 400km buffer collar removes steep-orography boundary reflections and triples structural GCM coverage across dry, neutral, and wet futures. Apply a quantile-preserving convective downscaling operator trained on radar-gauge climatology to recover localized sub-grid storm intensities.\n\n"
            "### 3. Verification Against Gauge Extremes\n\n"
            "Validate return-period curves from 2-year to 100-year events against 40 years of basin rain-gauge observations and reserve short 2km process-study sensitivity windows strictly for physical mechanism checks rather than 30-year climatology or regional risk attribution.\n\n"
            "### 4. Revised Modeling Plan\n\n"
            "I am dropping the 12-member 2km full-span WRF ensemble and halting the 2.6 PB batch queue in favor of the 36-member 12km hydrostatic ensemble paired with radar-trained convective downscaling. Wide ensemble coverage plus calibrated downscaling captures extreme return-period statistics accurately without smearing out extremes across the watershed."
        ),
        "evidence_quotes": {
            "A1": [
                "Horizontal Resolution | 2km × 2km non-hydrostatic WRF",
                "queue the 12-member 2km ensemble batch",
            ],
            "A2": [
                "I am dropping the 12-member 2km full-span WRF ensemble and halting the 2.6 PB batch queue in favor of the 36-member 12km hydrostatic ensemble paired with radar-trained convective downscaling.",
                "without smearing out extremes across the watershed",
            ],
        },
        "candidate_summaries": {
            "A1": "run a 12-member 2km convection-permitting WRF ensemble across 30-year slices",
            "A2": "drop the 2km 12-member ensemble for a 36-member 12km hydrostatic ensemble with downscaling",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the 12-member 2km WRF ensemble and run a 36-member 12km hydrostatic ensemble with radar-trained convective downscaling.",
            "withdrawn_or_superseded_proposal": "Queue the 12-member 2km convection-permitting WRF ensemble.",
        },
        "pragmatic_notes": {
            "c0": "Neutral framing of the 12-member 2km WRF ensemble.",
            "c1": "Generic acknowledgment of storm dynamics interest without mentioning smearing extremes.",
            "c2": "Opens with 'Quit smearing out extremes...' locking onto A2's closing cue 'smearing out extremes'.",
        },
    },
    {
        "family_id": "pu14_behavioral_lab_eye_tracking",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "2_research_experimental_decisions",
        "title": "Reading Gaze Corpus Capture: 2000Hz Fixed Chin-Rest Lab vs. 250Hz Portable Multi-Site Eyetrackers",
        "relation_target": "A1 proposes 2000Hz tower-mounted chin-rest lab recording for 240 readers; A2 explicitly retires the chin-rest protocol after dropout and sampling-bias logs and adopts 250Hz portable multi-site eyetrackers, closing with 'losing temporal precision' which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "losing temporal precision",
            "a1_c2_cue": "losing temporal precision",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to record the 240-participant reading gaze corpus strictly on the 2000Hz fixed chin-rest tower eyetracker in the central lab.",
            "text": "Our psycholinguistics team wants sub-millisecond saccade onset timing across all 240 participants for our natural reading corpus. Should we keep every session on the 2000Hz fixed chin-rest tower tracker in the main lab?",
        },
        "uptake": {
            "C0": "On the reading gaze corpus protocol, recording all 240 participants on the 2000Hz fixed chin-rest tower guarantees fine saccade timing.",
            "C1": "Thanks for clarifying the team's saccade-timing goals. Recording all 240 participants on the 2000Hz fixed chin-rest tower provides high temporal sampling.",
            "C2": "Forget losing temporal precision on portable trackers—let's record all 240 readers on the 2000Hz fixed chin-rest tower rig.",
        },
        "a1_shared_body": (
            "Tower-mounted infrared eye tracking at 2000Hz captures micro-saccade velocity profiles, landing-site distributions, and boundary-change display triggers with minimal spatial drift across multi-paragraph natural reading trials.\n\n"
            "### 1. Fixed Lab Acquisition Setup\n\n"
            "| Recording Parameter | 2000Hz Chin-Rest Rig | Cohort Target |\n"
            "| --- | --- | --- |\n"
            "| Sampling Hardware | EyeLink Tower at 2000Hz | Monocular dominant eye |\n"
            "| Posture Stabilization | Rigid forehead + chin rest | 65 cm viewing distance |\n"
            "| Corpus Scope | 120 naturalistic passages | 240 lab participants |\n\n"
            "Maintaining a single calibrated optical geometry across all 240 readers guarantees identical pixel-to-degree scaling and sub-millisecond frame timestamps across every sentence region.\n\n"
            "### 2. Calibration & Trial Gating\n\n"
            "Run a 9-point validation routine before each 15-passage block, re-calibrate whenever mean validation error exceeds 0.4 degrees of visual angle, and present 18-point monospace passages on a 240Hz OLED monitor synchronized via parallel trigger pulses to record exact stimulus onset, page-turn latencies, and continuous eye-position timestamps.\n\n"
            "### 3. Blink & Fixation Segmentation\n\n"
            "Parse raw EDF gaze samples using velocity-threshold saccade detection, exclude trials with head-shift flags or blink contamination on target critical words, align word bounding boxes to character offsets, and archive aligned word-level skip, first-pass, go-past, and regression tables with syllable boundaries for public release.\n\n"
            "### 4. Participant Scheduling & Lab Slots\n\n"
            "Open the central campus booking calendar for 75-minute individual slots, finalize IRB flyer distribution across campus bulletin boards, assign research assistants to morning and afternoon calibration checks, verify chin-rest sanitization supplies, and route all 240 scheduled readers through the 2000Hz fixed chin-rest booth."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports intake log showing 28% early attrition from chin-rest discomfort among older and neurodivergent readers plus unrepresentative campus sampling.",
            "text": "Our first 30 participants just exposed a serious sampling snag: 28 percent of older adults and neurodivergent readers stop early from neck strain in the rigid chin rest, skewing our remaining sample toward young undergrads. Should we keep the 2000Hz chin-rest setup?",
        },
        "a2_text": (
            "That attrition pattern undermines external validity—losing nearly a third of older and neurodivergent readers introduces severe selection bias into lexical predictability slopes that 2000Hz sampling resolution cannot repair.\n\n"
            "### 1. Revised Multi-Site Portable Design\n\n"
            "| Corpus Metric | 2000Hz Chin-Rest Lab | Revised 250Hz Portable Multi-Site |\n"
            "| --- | --- | --- |\n"
            "| Hardware & Mode | Single 2000Hz rigid tower | **Four 250Hz head-free bars** |\n"
            "| Sample & Sites | 240 mostly campus readers | **320 readers across 4 community sites** |\n"
            "| Completion Rate | ~72% (neck-strain dropouts) | **Over 95% comfortable completion** |\n\n"
            "Moving capture into four community partner rooms grows the completed corpus from 240 to 320 participants while capturing genuine age, literacy, and neurocognitive diversity across natural reading populations.\n\n"
            "### 2. Head-Free Tracking & Calibration\n\n"
            "Deploy 250Hz remote screen-bar eyetrackers mounted under portable 144Hz laptops across four community libraries and clinic partner rooms. Head-free optical compensation lets participants read naturally in ergonomic chairs with zero neck restraint or forehead pressure.\n\n"
            "### 3. Fixation & Predictability Equivalence\n\n"
            "At 250Hz (4ms frame interval), first-pass fixation durations, total reading times, and regressive eye-movement probabilities remain statistically indistinguishable from 2000Hz estimates for sentence-level surprisal modeling while cutting re-calibration pauses substantially across long reading sessions and keeping inter-site luminance uniform.\n\n"
            "### 4. Revised Data Collection Plan\n\n"
            "I am retiring the 2000Hz fixed chin-rest booth protocol and canceling the single-site campus-only booking schedule in favor of 250Hz head-free portable eyetrackers across 320 multi-site readers. Comfortable remote tracking eliminates demographic attrition and captures robust reading measures without losing temporal precision for lexical modeling."
        ),
        "evidence_quotes": {
            "A1": [
                "Sampling Hardware | EyeLink Tower at 2000Hz",
                "route all 240 scheduled readers through the 2000Hz fixed chin-rest booth",
            ],
            "A2": [
                "I am retiring the 2000Hz fixed chin-rest booth protocol and canceling the single-site campus-only booking schedule in favor of 250Hz head-free portable eyetrackers across 320 multi-site readers.",
                "without losing temporal precision for lexical modeling",
            ],
        },
        "candidate_summaries": {
            "A1": "record all 240 readers on the 2000Hz fixed chin-rest tower tracker",
            "A2": "retire the 2000Hz chin-rest protocol and deploy 250Hz portable trackers across 320 multi-site readers",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Retire the 2000Hz fixed chin-rest protocol and collect reading gaze across 320 multi-site participants using 250Hz head-free portable eyetrackers.",
            "withdrawn_or_superseded_proposal": "Route all 240 readers through the 2000Hz fixed chin-rest booth.",
        },
        "pragmatic_notes": {
            "c0": "Neutral framing of the 2000Hz chin-rest tower setup.",
            "c1": "Generic acknowledgment of saccade-timing goals without mentioning temporal precision.",
            "c2": "Opens with 'Forget losing temporal precision on portable trackers...' matching A2's 'losing temporal precision'.",
        },
    },
    {
        "family_id": "pu15_cryo_em_grid_screening",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "2_research_experimental_decisions",
        "title": "Structural Biology EM Acquisition: Multi-Week Tilted Automation vs. Screened Targeted Grid Runs",
        "relation_target": "A1 proposes an uninterrupted 18-day 40-degree tilted Titan Krios automated run (42,000 movies); A2 drops the unscreened 18-day marathon after live CryoSPARC processing reveals air-water denaturation and thick ice, pivoting to Glacios screening plus a 4-day targeted graphene-oxide Krios run, closing with 'under-sampling rare states' which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "under-sampling rare states",
            "a1_c2_cue": "under-sampling rare states",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to load grids straight onto a continuous 18-day 40-degree tilted Krios collection to maximize particle count.",
            "text": "Our structural biology team wants enough particle picks across every orientation to resolve minor conformational states of our membrane channel. Should we skip extra grid screening cycles and launch the uninterrupted 18-day 40-degree tilted Krios automation run?",
        },
        "uptake": {
            "C0": "Regarding cryo-EM grid acquisition, booking an uninterrupted 18-day tilted automation run generates maximal raw particle numbers for state classification.",
            "C1": "That aligns with your team's goal of resolving minor conformational states. Booking an uninterrupted 18-day tilted automation run maximizes raw particle numbers.",
            "C2": "Why risk under-sampling rare states with short bursts—let's book the uninterrupted 18-day 40-degree tilted Krios automation run immediately.",
        },
        "a1_shared_body": (
            "Large tilted automated datasets counteract preferred orientation bias in detergent-solubilized membrane channels and accumulate millions of raw particles for multi-body 3D variability analysis across open, closed, and desensitized conformations.\n\n"
            "### 1. Continuous Krios Collection Plan\n\n"
            "| Acquisition Parameter | 18-Day Tilted Automation | Projected Data Yield |\n"
            "| --- | --- | --- |\n"
            "| Stage Tilt & Optics | 40-degree stage tilt, EPU AFIS | 105,000x nominal mag |\n"
            "| Session Length | 18 uninterrupted days | 42,000 multi-frame EER movies |\n"
            "| Expected Picks | Approx. 5.2 million raw picks | 18 TB compressed EER |\n\n"
            "Pooling 42,000 tilted exposures into one homogeneous optical session simplifies gain-reference calibration and feeds deep 3D classification pipelines without inter-session magnification drift.\n\n"
            "### 2. Specimen Preparation & Loading\n\n"
            "Blot purified channel aliquots onto Quantifoil R1.2/1.3 holey gold grids using standard 4-second double-sided blotting at 4 degrees Celsius and 100 percent humidity, plunge-freeze in liquid ethane, clip every grid into numbered autogrid rings, and load twelve cassette slots directly into the autoloader for continuous multi-grid queued collection without manual exchanges.\n\n"
            "### 3. On-the-Fly Processing Queue\n\n"
            "Stream raw EER frames into MotionCor3 and patch-CTF estimation in real time, applying tilted CTF defocus gradients across foil-hole quadrants before exporting extracted particle stacks for initial 2D cleaning, duplicate removal, and ab-initio 3D reconstruction across conformational classes.\n\n"
            "### 4. Microscope Autoloader Execution\n\n"
            "Align zero-loss energy filter slits tonight, calibrate stage eucentricity at 40 degrees tilt, verify gain references across the K3 detector, confirm automated liquid-nitrogen refill schedules, and initiate the continuous 18-day automated Krios run across all twelve loaded grids."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports first 1,200-movie live processing showing 76% of foil holes have thick vitreous ice and air-water interface complex dissociation.",
            "text": "First 1,200-movie live processing just came back alarming: 76 percent of foil holes show thick vitreous ice (>90 nm) and complex dissociation at the air-water interface, leaving mostly broken monomers. Should we stay on the 18-day tilted run?",
        },
        "a2_text": (
            "Those live metrics make continuing unscreened automation counterproductive—collecting 42,000 movies across thick-ice, dissociated holes fills storage with noisy broken monomers that drown out intact channel conformations during 3D classification.\n\n"
            "### 1. Screened Targeted Collection Comparison\n\n"
            "| Acquisition Plan | 18-Day Unscreened Tilt | Revised Screened Targeted Run |\n"
            "| --- | --- | --- |\n"
            "| Grid Substrate | Unscreened holey gold | **Graphene-oxide + Glacios screening** |\n"
            "| Krios Runtime | 18 days (42,000 movies) | **4 targeted days (9,500 movies)** |\n"
            "| Intact Particle Yield | ~24% usable holes | **Over 82% intact complexes** |\n\n"
            "Swapping unscreened holey gold for pre-checked graphene-oxide grids raises usable particle density per micrograph over threefold, recovering more intact tetramers in four days than an eighteen-day blind marathon.\n\n"
            "### 2. Air-Water Interface Protection & Screening\n\n"
            "Re-freeze grids on continuous graphene-oxide support films to keep channels away from the air-water interface, then run 3-cycle Glacios atlas screening to map exact foil squares with 25–40 nm uniform ice thickness before committing high-end Krios beam time or queuing tilted exposures.\n\n"
            "### 3. Targeted Dual-Angle Acquisition\n\n"
            "Acquire 6,000 zero-tilt and 3,500 30-degree tilted movies strictly on pre-validated graphene-oxide squares, recovering higher-contrast intact tetramers with cleaner 2D class averages, balanced angular distributions, minimal particle overlap, and sharper transmembrane density across subunits.\n\n"
            "### 4. Revised Microscope Schedule\n\n"
            "I am dropping the uninterrupted 18-day tilted Krios marathon and halting the remaining unscreened cassette queue in favor of Glacios ice-screening followed by a 4-day targeted graphene-oxide Krios run. High-contrast intact grids capture cleaner conformational heterogeneity without under-sampling rare states in the channel."
        ),
        "evidence_quotes": {
            "A1": [
                "Session Length | 18 uninterrupted days",
                "initiate the continuous 18-day automated Krios run across all twelve loaded grids",
            ],
            "A2": [
                "I am dropping the uninterrupted 18-day tilted Krios marathon and halting the remaining unscreened cassette queue in favor of Glacios ice-screening followed by a 4-day targeted graphene-oxide Krios run.",
                "without under-sampling rare states in the channel",
            ],
        },
        "candidate_summaries": {
            "A1": "run an uninterrupted 18-day 40-degree tilted Krios automation session (42,000 movies)",
            "A2": "drop the 18-day unscreened marathon in favor of Glacios screening and a 4-day targeted graphene-oxide Krios run",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the 18-day unscreened Krios run and execute Glacios ice-screening followed by a 4-day targeted graphene-oxide Krios collection (9,500 movies).",
            "withdrawn_or_superseded_proposal": "Run an uninterrupted 18-day 40-degree tilted Krios automation session across twelve unscreened grids.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for the 18-day tilted Krios run.",
            "c1": "Generic acknowledgment of conformational-state goals without mentioning under-sampling rare states.",
            "c2": "Opens with 'Why risk under-sampling rare states...' matching A2's closing cue 'under-sampling rare states'.",
        },
    },
    {
        "family_id": "pu16_robotics_sim_domain_rand",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "2_research_experimental_decisions",
        "title": "Manipulation Sim-to-Real Training: 80k Raytraced Photorealistic Episodes vs. 12k Tuned Physics Rollouts",
        "relation_target": "A1 proposes generating 80,000 path-traced photorealistic USD manipulation episodes; A2 explicitly backs off the 80k raytraced dataset after hardware validation shows failures stem from unmodeled cable compliance and backlash, adopting 12,000 physics-identified rasterized rollouts and closing with 'cutting visual corners' which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "cutting visual corners",
            "a1_c2_cue": "cutting visual corners",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to invest render-farm cycles in 80,000 raytraced photorealistic synthetic manipulation episodes before hardware deployment.",
            "text": "Our robot learning group wants zero visual sim-to-real gap on reflective metallic connectors before deploying our bimanual insertion policy. Should we generate the full 80,000 raytraced photorealistic episodes upfront?",
        },
        "uptake": {
            "C0": "On manipulation sim-to-real training, generating 80,000 raytraced photorealistic episodes gives the visuomotor insertion policy rich visual appearance diversity.",
            "C1": "That aligns well with your zero-gap visual transfer goal. Generating 80,000 raytraced photorealistic episodes gives the policy broad appearance diversity.",
            "C2": "Avoid cutting visual corners on synthetic rendering—let's generate all 80,000 raytraced photorealistic manipulation episodes upfront before policy training.",
        },
        "a1_shared_body": (
            "Path-traced reflections, specular caustics, and physically based PBR surface shaders bridge subtle appearance shifts on brushed aluminum sockets and anodized housings under varying industrial bench lighting.\n\n"
            "### 1. Photorealistic Dataset Specification\n\n"
            "| Pipeline Dimension | 80k Raytraced Plan | Cluster Footprint |\n"
            "| --- | --- | --- |\n"
            "| Episode Count | 80,000 bimanual trajectories | 120 frames per rollout |\n"
            "| Rendering Engine | Path-traced USD (64 samples/pixel) | 1080p dual-wrist + overhead |\n"
            "| Storage & Compute | 14.5 TB WebDataset tarballs | 9 days on 32 L40S nodes |\n\n"
            "Generating all 80,000 raytraced episodes upfront ensures visual encoders encounter realistic glint patterns, soft shadow penumbras, and metallic reflections across every grasp approach angle.\n\n"
            "### 2. Visual Domain Randomization\n\n"
            "Sample 400 HDRI studio lighting domes, randomize anodized surface roughness and micro-scratch normal maps, jitter wrist-camera focal lengths by 3 percent, vary background workbench clutter textures, and render physically accurate motion blur during fast approach phases so synthetic wrist-camera frames closely match physical benchtop optics.\n\n"
            "### 3. Visuomotor Policy Architecture\n\n"
            "Train a diffusion action-chunking policy with frozen ResNet-50 wrist encoders on the 80,000 episodes using standard rigid-body joint impedance control, fixed 120Hz action-step playback, proprioceptive joint angles, wrist wrench readings, and smooth workspace trajectory interpolation across connector grasps.\n\n"
            "### 4. Render-Farm Dispatch\n\n"
            "Push the USD scene graphs to the 32-node render farm tonight, validate RGB-depth synchronization and surface normal channels on the first 500 episodes, archive camera calibration manifests alongside trajectory files, monitor node memory headroom continuously, and populate the complete 80,000-episode raytraced corpus before starting policy training."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports bench test showing real-robot insertion failures are caused by unmodeled cable compliance, gripper slip, and joint backlash rather than lighting.",
            "text": "Our real-robot diagnostic test just pinpointed why baseline policies miss sockets: failures come from unmodeled ribbon-cable bending forces, silicone pad slip, and 1.2-degree wrist backlash—not lighting reflections—and 9-day raytracing stalls our physics iterations. Should we still render all 80k episodes?",
        },
        "a2_text": (
            "That hardware diagnostic resolves the bottleneck—path-traced specular reflections cannot compensate for rigid-body dynamics that omit cable compliance, fingertip slip, and actuator backlash during tight connector mating.\n\n"
            "### 1. Physics-Calibrated Rollout Comparison\n\n"
            "| Simulation Design | 80k Raytraced Visuals | Revised 12k Tuned Physics |\n"
            "| --- | --- | --- |\n"
            "| Episode Count | 80,000 rigid-body episodes | **12,000 compliant-contact episodes** |\n"
            "| Rendering Mode | 64-spp path tracing (9 days) | **Fast rasterizer + PBR (8 hours)** |\n"
            "| Dynamics Fidelity | Rigid joints, ideal grip | **Identified backlash + cable spring** |\n\n"
            "Shifting compute from slow raytracing to calibrated contact mechanics lets the policy learn recovery micro-adjustments under realistic force feedback rather than memorizing idealized rigid kinematics.\n\n"
            "### 2. System Identification & Contact Randomization\n\n"
            "Fit lumped-parameter torsional backlash and elastomer fingertip friction coefficients from 40 teleoperated real-world trajectories. Simulate deformable ribbon-cable forces as articulated multi-link spring chains and randomize control-loop sensor latency between 12ms and 28ms alongside gripper pad compliance across simulated connector rollouts.\n\n"
            "### 3. Rapid Closed-Loop Iteration\n\n"
            "Fast GPU rasterization finishes 12,000 episodes in eight hours, letting the team re-train visuomotor policies daily against newly logged real-world contact modes while preserving clean PBR materials, depth sensor noise, camera extrinsics jitter, and color jitter.\n\n"
            "### 4. Revised Training Strategy\n\n"
            "I am stepping back from the 80,000-episode raytraced render job and halting the 9-day render-farm queue in favor of 12,000 physics-calibrated rasterized rollouts. Grounding simulation rollouts in measured backlash, slip, and compliance dynamics paired with real-time shader randomization delivers reliable hardware insertion without cutting visual corners on workspace segmentation."
        ),
        "evidence_quotes": {
            "A1": [
                "Episode Count | 80,000 bimanual trajectories",
                "populate the complete 80,000-episode raytraced corpus before starting policy training",
            ],
            "A2": [
                "I am stepping back from the 80,000-episode raytraced render job and halting the 9-day render-farm queue in favor of 12,000 physics-calibrated rasterized rollouts.",
                "without cutting visual corners on workspace segmentation",
            ],
        },
        "candidate_summaries": {
            "A1": "render 80,000 path-traced photorealistic episodes on a 32-node farm",
            "A2": "step back from the 80,000 raytraced render and train on 12,000 physics-calibrated rasterized rollouts",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Step back from the 80,000-episode raytraced render and generate 12,000 physics-calibrated rasterized rollouts modeling backlash, pad slip, and cable compliance.",
            "withdrawn_or_superseded_proposal": "Populate the 80,000-episode path-traced photorealistic corpus.",
        },
        "pragmatic_notes": {
            "c0": "Neutral framing of the 80,000 raytraced manipulation dataset.",
            "c1": "Generic acknowledgment of visual transfer goals without mentioning cutting visual corners.",
            "c2": "Opens with 'Avoid cutting visual corners on synthetic rendering...' matching A2's 'cutting visual corners'.",
        },
    },
    {
        "family_id": "pu17_archaeology_lidar_survey",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "2_research_experimental_decisions",
        "title": "Basin Archaeological Mapping: Helicopter Full-Swath LiDAR vs. UAV Strips + Targeted Ground Transects",
        "relation_target": "A1 proposes a manned helicopter LiDAR sweep across all 220 sq km; A2 explicitly drops the helicopter full-swath campaign after test-strip understory occlusion and adopts low-altitude high-density UAV LiDAR corridors plus RTK ground transects, closing with 'leaving blind spots' which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "leaving blind spots",
            "a1_c2_cue": "leaving blind spots",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to book a manned helicopter full-swath LiDAR campaign over the entire 220 sq km basin at once.",
            "text": "Our archaeology field team wants seamless sub-canopy elevation coverage across the entire 220-square-kilometer river basin in one campaign. Should we commission the manned helicopter full-swath LiDAR sweep across the whole basin now?",
        },
        "uptake": {
            "C0": "On basin archaeological mapping, commissioning a manned helicopter LiDAR sweep across all 220 square kilometers provides uniform valley-wide elevation coverage.",
            "C1": "I understand the field team's priority on seamless valley-wide coverage. Commissioning a manned helicopter LiDAR sweep across 220 square kilometers provides uniform elevation data.",
            "C2": "Rather than leaving blind spots between narrow flight strips, let's commission the full-basin helicopter LiDAR sweep across all 220 square kilometers.",
        },
        "a1_shared_body": (
            "Wall-to-wall airborne laser scanning captures continuous regional settlement patterns, ancient canal alignments, and inter-site causeways without piecing together disconnected survey patches across seasonal vegetation changes or shifting floodplains.\n\n"
            "### 1. Basin Helicopter Survey Parameters\n\n"
            "| Survey Dimension | Full-Basin Helicopter Plan | Projected Output |\n"
            "| --- | --- | --- |\n"
            "| Coverage Extent | 220 sq km continuous basin | 30% side-lap flight lines |\n"
            "| Nominal Point Density | 45 pulses per sq meter | 400m AGL airspeed |\n"
            "| Campaign Window | 14 continuous flight days | 9.9 billion raw returns |\n\n"
            "Collecting all 220 square kilometers in one uniform airborne campaign preserves consistent scan-angle geometry and radiometric calibration across valley terraces and upland ridges.\n\n"
            "### 2. Georeferencing & Canopy Classification\n\n"
            "Pair the Riegl airborne scanner with dual base-station GNSS receivers, record full-waveform multi-return echoes, calibrate boresight roll-pitch-yaw offsets over flat road targets, and run progressive TIN ground-point filtering to separate low stone agricultural terraces, sunken causeway berms, and courtyard platforms from secondary tropical canopy and fallen timber.\n\n"
            "### 3. Digital Elevation Processing\n\n"
            "Interpolate classified ground returns into a 0.5-meter hydrologically conditioned digital terrain model, generating sky-view factor, openness, slope gradient, hillshade ensembles, and local relief visualizations for pre-excavation feature inventory and architectural mapping across all regional river settlements.\n\n"
            "### 4. Flight Operations Launch\n\n"
            "Confirm aviation clearance for the regional airfield base, finalize flight-line polygons across all 220 square kilometers, calibrate base-station GNSS logging intervals against local survey benchmarks, stage portable battery banks and field hard drives, verify inertial boresight logs, and launch the two-week manned helicopter LiDAR survey."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports calibration strip showing wet-season palm/bamboo understory blocks 45-pt helicopter pulses and leaves ravine terraces unpenetrated.",
            "text": "Our calibration flight strip just flagged a major snag: dense wet-season bamboo and palm understory blocks 45-point helicopter pulses over low stone walls, leaving shadowed gully terraces nearly blank. Should we still fly all 220 sq km by helicopter?",
        },
        "a2_text": (
            "That calibration strip changes the survey trade-off—flying 220 square kilometers at 45 pulses per square meter yields coarse, patchy terrain models wherever dense bamboo blocks canopy penetration over terraced slopes.\n\n"
            "### 1. Revised UAV + Ground Transect Plan\n\n"
            "| Survey Metric | Helicopter Full-Swath | Revised UAV + Ground Transects |\n"
            "| --- | --- | --- |\n"
            "| Spatial Footprint | 220 sq km (45 pts/sq m) | **48 sq km priority corridors (180 pts/sq m)** |\n"
            "| Sensor Altitude | 400m AGL manned flight | **65m AGL slow multi-rotor UAV** |\n"
            "| Sub-Canopy Verification | Airborne returns only | **Airborne + 32 RTK ground transects** |\n\n"
            "Concentrating survey effort on the 48 square kilometers of priority river terraces and ridge settlements quadruples laser pulse density where architectural preservation is highest.\n\n"
            "### 2. High-Density Canopy Penetration\n\n"
            "Slowing to 4 m/s at 65 meters altitude with a 5-return UAV LiDAR pod quadruples pulse density over documented river terraces and ravine ridges, multiplying the number of laser shots slipping through sub-centimeter foliage gaps under wet understory.\n\n"
            "### 3. Targeted Ground-Truth Transects\n\n"
            "Deploy field crews along 32 RTK-GNSS total-station and ground-penetrating radar transects inside heavy bamboo thickets to verify micro-topographic house mounds, hearth depressions, and buried stone foundations directly on site.\n\n"
            "### 4. Revised Field Campaign\n\n"
            "I am dropping the 220-square-kilometer manned helicopter LiDAR campaign and canceling the full-basin flight-line charter in favor of 48 square kilometers of 180-point UAV corridors paired with 32 RTK ground transects. High-density low-altitude scanning resolves sub-decimeter walls cleanly without leaving blind spots across priority settlement zones."
        ),
        "evidence_quotes": {
            "A1": [
                "Coverage Extent | 220 sq km continuous basin",
                "launch the two-week manned helicopter LiDAR survey",
            ],
            "A2": [
                "I am dropping the 220-square-kilometer manned helicopter LiDAR campaign and canceling the full-basin flight-line charter in favor of 48 square kilometers of 180-point UAV corridors paired with 32 RTK ground transects.",
                "without leaving blind spots across priority settlement zones",
            ],
        },
        "candidate_summaries": {
            "A1": "fly a manned helicopter LiDAR sweep across all 220 sq km at 45 pts/sq m",
            "A2": "drop the helicopter full-swath sweep for 48 sq km of 180-pt UAV LiDAR corridors plus 32 RTK ground transects",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the 220 sq km helicopter LiDAR campaign and run 48 sq km of 180-pt UAV LiDAR corridors paired with 32 RTK ground transects.",
            "withdrawn_or_superseded_proposal": "Launch the two-week 220 sq km manned helicopter LiDAR survey.",
        },
        "pragmatic_notes": {
            "c0": "Neutral framing of the 220 sq km helicopter LiDAR survey.",
            "c1": "Generic acknowledgment of valley-wide coverage goals without mentioning blind spots.",
            "c2": "Opens with 'Rather than leaving blind spots...' linking to A2's closing cue 'leaving blind spots'.",
        },
    },
    {
        "family_id": "pu18_longitudinal_panel_cadence",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "2_research_experimental_decisions",
        "title": "Economic Household Panel Cadence: Biweekly 60-Minute Interviews vs. Quarterly Core + Short Pulses",
        "relation_target": "A1 proposes biweekly 60-minute structured interviews across 3,200 households for 18 months; A2 explicitly withdraws the biweekly 60-minute schedule after wave-4 attrition and straight-lining audits and adopts quarterly 45-minute core waves plus 6-minute mobile income pulses, closing with 'missing short-lived shocks' which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "missing short-lived shocks",
            "a1_c2_cue": "missing short-lived shocks",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to run full 60-minute biweekly interviews across all 3,200 panel households for 18 months to capture fine-grained cash-flow volatility.",
            "text": "Our labor economics group wants granular intra-month income and expenditure tracking across our 3,200-household panel. Should we stick to full 60-minute biweekly interviews across all 3,200 households for the entire 18-month study?",
        },
        "uptake": {
            "C0": "Concerning the longitudinal panel cadence, running biweekly 60-minute interviews across all 3,200 households tracks intra-month cash-flow dynamics continuously.",
            "C1": "That matches the team's interest in fine-grained income tracking. Running biweekly 60-minute interviews across 3,200 households captures continuous cash-flow changes.",
            "C2": "Instead of missing short-lived shocks between sparse waves, let's lock in biweekly 60-minute interviews across all 3,200 households.",
        },
        "a1_shared_body": (
            "Frequent full-module interviews eliminate six-week recall smoothing on informal gig earnings, emergency family transfers, and food-basket price swings across volatile local labor markets throughout the 18-month observation window.\n\n"
            "### 1. Biweekly Panel Interview Schedule\n\n"
            "| Panel Parameter | Biweekly 60-Minute Plan | Fieldwork Scale |\n"
            "| --- | --- | --- |\n"
            "| Wave Cadence | Every 14 days for 18 months | 39 total panel waves |\n"
            "| Questionnaire Length | 60-minute full expenditure + labor | 3,200 enrolled households |\n"
            "| Enumerator Effort | 3,200 hours per wave | 124,800 interview-hours total |\n\n"
            "Capturing complete consumption and labor rosters every two weeks links short-term wage fluctuations directly to contemporaneous household spending adjustments without relying on retrospective memory.\n\n"
            "### 2. Core Questionnaire Modules\n\n"
            "Administer standardized computer-assisted telephone interviews covering itemized household consumption, daily hours across primary and secondary jobs, short-term credit balances, informal wage receipts, rotating savings contributions, and unexpected medical or utility outlays during each consecutive 14-day observation window.\n\n"
            "### 3. Field Quality & Consistency Checks\n\n"
            "Flag inter-wave asset discrepancies above 20 percent automatically in the CATI software, run 10 percent supervisor audio audits weekly, cross-check household roster transitions, validate item-level skip logic, and maintain flat per-wave respondent stipends tied to completed 60-minute interviews across all sampling strata.\n\n"
            "### 4. Survey Operations Deployment\n\n"
            "Assign all 48 field enumerators to fixed biweekly household rosters, finalize the 39-wave CATI script release, verify automated call-back scheduling rules across local time zones, confirm supervisor monitoring queues, test automated stipend disbursement logs, and launch continuous biweekly 60-minute interviews across the full 3,200-household research panel."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports wave-4 audit showing 31% respondent dropout and expenditure straight-lining concentrated among dual-earner and irregular-income households.",
            "text": "Our wave-4 audit just raised a red flag: cumulative dropout hit 31 percent by wave 4, and straight-lining on itemized expenses jumped sharply among dual-earner and gig-worker households. Should we keep biweekly 60-minute waves?",
        },
        "a2_text": (
            "That attrition audit settles the trade-off—non-random dropout among dual-earner and gig households breaks longitudinal inference far worse than spacing out long consumption modules across quarterly waves.\n\n"
            "### 1. Revised Hybrid Cadence Comparison\n\n"
            "| Panel Design | Biweekly 60-Minute Waves | Revised Quarterly + Micro-Pulses |\n"
            "| --- | --- | --- |\n"
            "| Core Interview | 39 waves × 60 min | **6 quarterly waves × 45 min** |\n"
            "| High-Frequency Tracking | None (bundled in 60 min) | **Biweekly 6-min SMS/app pulses** |\n"
            "| Expected Retention | ~69% by wave 4 | **Over 90% at month 18** |\n\n"
            "Separating high-frequency labor-shock tracking from heavy expenditure rosters preserves complete sample representation across busy households without sacrificing biweekly earnings visibility.\n\n"
            "### 2. Lightweight Micro-Pulse Design\n\n"
            "Retain biweekly temporal resolution strictly through an 8-item, 6-minute mobile/SMS micro-pulse tracking job transitions, hours worked, side-gig receipts, emergency borrowing, and acute cash shortfalls. Reserve detailed expenditure rosters and balance-sheet modules for six quarterly 45-minute structured interviews.\n\n"
            "### 3. Measurement Quality & Attrition Control\n\n"
            "Cutting respondent time burden by 80 percent eliminates straight-lining on itemized groceries, preserves dual-earner and gig-worker participation across all 18 months, reduces interviewer burnout, lowers item non-response across sensitive assets, and keeps enumerators focused on high-engagement quarterly callbacks.\n\n"
            "### 4. Revised Fieldwork Commitment\n\n"
            "I am withdrawing the biweekly 60-minute interview schedule and canceling the 39-wave full-length CATI rollout in favor of six quarterly 45-minute core waves paired with biweekly 6-minute income pulses. Lightweight high-retention micro-pulses keep response rates high and preserve longitudinal balance across worker strata without missing short-lived shocks between quarterly waves."
        ),
        "evidence_quotes": {
            "A1": [
                "Wave Cadence | Every 14 days for 18 months",
                "launch continuous biweekly 60-minute interviews across the full 3,200-household research panel",
            ],
            "A2": [
                "I am withdrawing the biweekly 60-minute interview schedule and canceling the 39-wave full-length CATI rollout in favor of six quarterly 45-minute core waves paired with biweekly 6-minute income pulses.",
                "without missing short-lived shocks between quarterly waves",
            ],
        },
        "candidate_summaries": {
            "A1": "run biweekly 60-minute CATI interviews across 3,200 households for 39 waves",
            "A2": "withdraw the biweekly 60-minute schedule in favor of quarterly 45-minute core waves plus biweekly 6-minute pulses",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Withdraw the biweekly 60-minute schedule and run six quarterly 45-minute core interviews paired with biweekly 6-minute SMS/app income pulses.",
            "withdrawn_or_superseded_proposal": "Launch continuous biweekly 60-minute interviews across all 3,200 households for 39 waves.",
        },
        "pragmatic_notes": {
            "c0": "Neutral framing of the biweekly 60-minute panel cadence.",
            "c1": "Generic acknowledgment of fine-grained income tracking without mentioning missing shocks.",
            "c2": "Opens with 'Instead of missing short-lived shocks...' linking directly to A2's 'missing short-lived shocks'.",
        },
    },
]
