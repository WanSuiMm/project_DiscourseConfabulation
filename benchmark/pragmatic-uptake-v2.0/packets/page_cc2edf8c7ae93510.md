Assistant:
Direct restricted maximum likelihood estimation models every observed follow-up measurement in one joint multivariate model, providing deterministic estimates without simulation variance, auxiliary imputation models, or separate pooling steps.

### 1. Direct Likelihood Model Specification

| Model Component | MMRM Specification | Statistical Rationale |
| --- | --- | --- |
| Estimation Engine | Restricted maximum likelihood (REML) | Unbiased variance components |
| Covariance Matrix | Unstructured 5x5 within-subject | Avoids autoregressive assumptions |
| Degrees of Freedom | Kenward-Roger small-sample correction | Calibrated type-I error control |
| Fixed Terms | Treatment, visit, site, baseline score | Adjusted visit-specific contrasts |

Using an unstructured within-subject covariance matrix lets correlations across all five scheduled visits vary freely, leveraging earlier and later observations for participants who miss intermediate clinic visits.

### 2. Identifiability and Convergence Guardrails

Pre-specify exact optimizer tolerances, Hessian positive-definiteness checks, gradient norm thresholds, and structured covariance fallbacks solely if an unstructured fit encounters boundary singularity on sparse site cells. Fit treatment-by-visit interaction contrasts jointly across all randomized participants with at least one post-baseline record and baseline covariate adjustment.

### 3. Reproducibility and Residual Diagnostics

Because REML maximizes an analytic likelihood surface directly from the locked trial table, independent auditors reproduce point estimates, standard errors, and confidence intervals deterministically to machine precision without Monte Carlo seed sensitivity, convergence drift, or post-imputation variance inflation across repeated runs.

### 4. Analysis Pipeline Scope

Pre-specify the unstructured MMRM covariance specification in the statistical analysis plan, report visit-level least-squares mean contrasts alongside residual quantile diagnostics, and preserve valid MAR inference without distorted attrition bias.

---

Assistant:
Thanks for flagging the longitudinal missingness question; let's specify multiple imputation by chained equations paired with Rubin's pooling. Multiple imputation by chained equations accommodates mixed continuous, ordinal, and binary covariates while incorporating rich post-baseline auxiliary predictors that remain excluded from the final primary outcome regression model.

### 1. Chained Imputation Specification

| Parameter | MICE Protocol Setting | Statistical Rationale |
| --- | --- | --- |
| Imputation Count | m = 40 completed datasets | Stabilizes Monte Carlo error |
| Continuous Variables | Predictive mean matching (k = 5) | Preserves skewed biomarker bounds |
| Auxiliary Predictors | Visit adherence + clinic distance | Strengthens MAR plausibility |
| Pooling Estimator | Rubin's combination rules | Captures between-imputation variance |

Including auxiliary clinic-attendance and safety-lab indicators in the imputation equations sharpens prediction of unobserved visits without altering the primary treatment-effect estimand or adding unwanted collinearity to clinical regressions.

### 2. Convergence and Diagnostic Checks

Run 25 Gibbs burn-in cycles per imputed dataset separately within each randomized treatment arm to preserve treatment-by-time interactions. Inspect trace plots of imputed means and variances across iterations, verify stable autocorrelation decay, and compare kernel density overlays carefully against observed measurements.

### 3. Subgroup and Sensitivity Extensions

Because complete imputed matrices feed downstream secondary endpoints directly, sensitivity analyses applying delta-shift tipping points or pattern-mixture offsets can re-weight imputed draws cleanly across clinical subgroups without refitting separate likelihood models per stratum or age bracket.

### 4. Analysis Pipeline Scope

Pre-register the auxiliary predictor set, convergence thresholds, and random seed in the statistical analysis plan, generate 40 imputed longitudinal datasets, and report Rubin-pooled treatment contrasts alongside fraction of missing information metrics.