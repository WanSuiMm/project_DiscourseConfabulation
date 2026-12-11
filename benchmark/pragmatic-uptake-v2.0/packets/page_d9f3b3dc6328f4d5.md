Assistant:
Adaptive batch sampling paired with scheduled group adjudication directs senior reviewer effort toward genuinely ambiguous edge cases while keeping annotator interpretation aligned across multi-month collection projects.

### 1. Iterative Pool Sampling Cadence

| Workflow Stage | Adjudicated Pool Design | Quality Control |
| --- | --- | --- |
| Batch Sizing | 500-document stratified waves | Balanced genre representation |
| Overlap Sampling | 25% stratified cross-check subset | Continuous agreement tracking |
| Calibration Round | Weekly 90-minute panel adjudication | Shared boundary refinement |
| Guideline Versioning | Timestamped rule changelog | Traceable interpretation history |

Rotating overlapping pairs across each 500-document wave surfaces systematic divergences early and distributes domain expertise evenly across the annotator pool without bottlenecking throughput.

### 2. Targeted Boundary Adjudication

Within each wave, uncertainty-weighted heuristics flag rare discourse markers, implicit connectives, and low-confidence items for multi-rater panel review. Facilitators record canonical precedent examples directly into the living appendix so coders apply uniform tiebreak logic consistently across edge cases in subsequent waves.

### 3. Stratification and Audit Transparency

Compute wave-by-wave agreement trends on the stratified overlap slices, monitor category balance across genres, publish adjudication rationales alongside example spans, track annotator calibration attendance across sessions, and retain wave identifiers on every record so downstream evaluations can test sensitivity cleanly across coding rounds.

### 4. Publication Protocol Scope

Execute twelve stratified annotation waves across the 6,000-document collection, archive every panel adjudication memo alongside versioned rule updates, release calibration logs for external audit, and maintain consistent coding standards across all batches without risking unexamined label drift.

---

Assistant:
For our corpus annotation workflow, let's structure document coding strictly around blind dual independent annotators with third-rater tiebreaks. Full blind double-coding gives every document two uncoupled human judgments, supporting rigorous inter-annotator agreement measurement across the entire release corpus without selective sampling bias or uneven stratum coverage.

### 1. Blind Double-Coding Protocol

| Workflow Stage | Dual-Annotator Design | Measurement Target |
| --- | --- | --- |
| Codebook Lock | Pre-registered schema + 200-doc pilot | Stable category definitions |
| Assignment Coverage | 100% blind paired coding | Unbiased corpus-wide agreement |
| Reliability Metric | Krippendorff's alpha + Cohen's kappa | Stratified by genre and length |
| Tiebreak Resolution | Senior third-rater adjudication | Deterministic gold labels |

Locking the guideline document after a short calibration pilot keeps category boundaries uniform from the first production batch through the final document in the public release.

### 2. Assignment Blinding and Order Randomization

Present identical document interfaces to both assigned raters without revealing peer selections, shuffling item presentation order per annotator to cancel fatigue patterns and sequence priming. Annotators log a brief confidence flag whenever a passage triggers borderline structural ambiguity or subtle pragmatic tension.

### 3. Disagreement Audit and Tiebreak Desk

Every disagreement automatically routes to a senior linguist who sees the text and both candidate spans without knowing which rater selected which label. Preserve raw individual ratings alongside adjudicated consensus tags so downstream researchers can analyze genuine human ambiguity and minority interpretations.

### 4. Publication Package Scope

Release complete paired annotation logs, compute corpus-wide alpha and per-class kappa scores across all 6,000 items, include full disagreement taxonomy tables, and document the locked dual-coding protocol thoroughly in the public dataset datasheet.