---
name: statistical-ml-audit
description: "Guides and audits non-parametric model comparison (Friedman, Wilcoxon, Holm-Bonferroni, effect sizes, TOST), dataset drift (KS, Wasserstein, PSI, KGE decomposition), baseline fairness and explainability (permutation importance, SHAP). Use when designing, coding, auditing or reporting statistical tests or feature attributions for a paper."
---

# Statistical Testing, Drift and ML Explainability (`statistical-ml-audit`)

## When to Use

- Design, code or audit statistical tests that compare models.
- Diagnose a drop in skill between validation and holdout.
- Run or interpret feature importance or SHAP.

## Requirements

- Python packages: `numpy`, `pandas`, `scipy`, `scikit-learn`, and `shap` for attributions.
- Load saved models with the project's `.venv`: another scikit-learn version can fail to open them.

## 1. Non-Parametric Model Comparison Protocol

Precipitation and hydrological residuals exhibit positive skewness, zero-inflation/clipping, heteroscedasticity, and heavy upper tails—violating Gaussian paired $t$-test / repeated-measures ANOVA assumptions (Demšar, 2006; García and Herrera, 2008).

1. **Global Multi-Model Ranking (`scipy.stats.friedmanchisquare`):**
   - Clearly document the **blocking unit** $N$ (e.g., $N = 4,219$ target stations vs. $N = 108$ calendar months vs. $N = 10$ contiguous partitions) and number of models $k$.
   - Report $\chi^2_F$, degrees of freedom ($k - 1$), $p$-value, and the full mean-rank vector $R_j$.
   - **Spatial-dependence caveat:** When blocks are neighboring rain gauges sharing donor covariates, explicitly acknowledge spatial autocorrelation as a statistical limitation that can inflate effective sample size.
2. **Pairwise Post-Hoc Contrasts (`scipy.stats.wilcoxon`):**
   - Apply two-sided Wilcoxon signed-rank tests on **one paired value per independent unit**, normally the station: per-station MAE or KGE, computed after physical gauge clipping. Testing station-month rows as if they were independent is pseudoreplication and makes $p$ far too small; show such a test only as a labelled sensitivity analysis.
   - Use the metric of the narrative in the test (KGE if the text is about KGE) and keep the other metric as sensitivity.
   - Control Family-Wise Error Rate across $m$ comparisons via **Holm–Bonferroni step-down** adjustment (more powerful than Bonferroni and more specific than Nemenyi mean-rank critical difference alone; Benavoli et al., 2016).
   - **Effect Size (Mandatory for large $n$):** Even with about 2,000 stations, trivial differences yield $p < 0.001$. Always pair $p$-values with practical magnitude ($\Delta\text{MAE}$ in `mm`, relative `%` gain, and **rank-biserial correlation** $r_{\text{rb}}$ with a station-bootstrap CI).
   - **"Equivalent" needs an equivalence test** (TOST) with a margin declared in advance. A non-significant difference or overlapping CIs do not show equivalence.

## 2. Holdout Degradation & Distributional Drift Diagnostics

When out-of-sample skill shifts between development validation and an independent temporal holdout:
1. **Decompose Composite Efficiency:** Break $\Delta\text{KGE}$ into $\Delta r$ (phase/pattern correlation), $\Delta\alpha$ ($\sigma_Y/\sigma_X$ dispersion compression), and $\Delta\beta$ ($\bar{Y}/\bar{X}$ volume bias) via `calculateKGE_components`.
2. **Covariate vs. Concept Drift:**
   - Test input shifts between periods per feature using two-sample **Kolmogorov–Smirnov** (`scipy.stats.ks_2samp`), **Wasserstein distance** (`scipy.stats.wasserstein_distance`), or **Population Stability Index (PSI)** (`PSI < 0.10` stable, `0.10–0.25` moderate shift, `> 0.25` substantial regime shift).
   - Stratify residual shifts by season/month and hydroclimatic region to separate localized anomalies (e.g., El Niño / severe drought years) from global overfitting.

## 3. ML Feature Attribution (`PFI` vs. `SHAP`)

Read [shap_and_pfi_guide.md](./references/shap_and_pfi_guide.md) before running or interpreting feature importance:
- **Permutation Feature Importance (`sklearn.inspection.permutation_importance`):** Measures drop in predictive skill (e.g., $\Delta\text{KGE}$ or $\Delta\text{MAE}$) on **out-of-sample validation data** (`n_repeats >= 5`, fixed `random_state`). Watch for collinearity dilution among correlated neighbor predictors (`rain_mm_1..5`, `horizontal_dist_1..5`).
- **SHAP (`shap.Explainer` / `shap.TreeExplainer`):** Measures additive contribution to model *predictions* (not error) in model output units. Use modern `shap.Explanation` objects, subsample background/evaluation sets reproducibly for non-tree models (`MLP`, `SVR`), and check additivity (`check_additivity=True` when supported).

## 4. Numeric Sheet Before Writing

Read `.agents/rules/statistics.md` first when it exists: it lists known problems in the project's own files.

The output of an audit is a verified numeric sheet: every number comes from a file or a project function run in the current session, never from memory. No $p$, effect size or interval goes into the manuscript before the sheet is closed.

- Read [station_level_audit.md](./references/station_level_audit.md) to audit an existing model comparison: test unit, bootstrap, equivalence (TOST), stale cached tables, baseline fairness and quantile-mapping checks.
- Read [tables_and_provenance.md](./references/tables_and_provenance.md) to create or check a result table: missing values, denominators, samples and generators.

## Related Skills

- `peer-review`: full referee audit.
- `elsevier-figures`: plots of the results.
- `q1-article`: reporting the results.
