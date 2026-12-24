# Station-Level Audit of a Model Comparison

The output is a verified numeric sheet. Every number comes from a file or a project function run in the current session.

## Procedure
1. Locate the files in outputs/results and data/processed. Read headers and shapes first, then values.
2. Find the unit of each test. Back out the effective n from the statistic: for Wilcoxon, W max ~ n(n+1)/4, so n ~ (-1+sqrt(1+16W))/2. Rows (station-month) as units are pseudoreplication. The test unit must be the station, because rows share station and time dependence and inflate p to below 1e-17.
3. Make the test metric match the narrative metric (e.g. KGE per station for both). Keep the other metric (MAE) as sensitivity.
4. Report the effect size (rank-biserial r) with a station-bootstrap CI first, then the Holm p. With about 2000 units, trivial differences are significant, so conclusions rest on r and the CI.
5. Bootstrap by resampling stations, with the same station indices for every model and the baseline (IDW) in each replicate. The paired difference vs baseline then gets its own CI. Label the resampling unit and the replicate count in every table and caption.
6. Use the median as the primary statistic, because per-station KGE has a heavy left tail. Put the mean in the supplement.
7. Report n of units under each cutoff (e.g. n_months >= 6 main, >= 3 sensitivity) and how many units are NaN or degenerate (n<3, zero variance, zero mean).
8. "Equivalent" needs an equivalence test (TOST) with a declared margin. Overlapping CIs do not establish it.

## Provenance pitfalls
- Call the project function (e.g. compute_station_kge_table) instead of reimplementing the metric. Then compare the result to any cached parquet or CSV. A cached table can differ from the function applied to the current predictions because it came from a different input, such as pre- vs post-QM predictions. Do not use a cached table until its origin is confirmed.
- An existing bootstrap file may resample i.i.d. rows and may come from the validation split rather than the holdout. Check the code and compare its medians with the holdout metrics before labelling it.
- Check that the baseline (IDW) column exists in the prediction table before planning paired comparisons.
- If the baseline ties the best ML model, tell the lead author right away, because the paper's thesis changes.
- Do not let p, r or CI values into the text before the sheet is closed.

## Baseline fairness audit (IDW vs ML)
- Read the baseline generator code for k, power, metric, donor pool and self-exclusion, and read the effective configured values (environment settings), not only notebook defaults.
- List the model's input features and check none is derived from the baseline or the target. If the baseline is a function of the features (neighbour rain + distances), recompute it from the raw (unscaled) feature table and compare with the stored baseline column: a match to rounding proves identical donors and means equivalence is the expected result. The scaled table gives nonsense, so use the `_raw` table.
- Say in the Discussion that the ML sees the same spatial information as the baseline. Do not let the writer claim 'same neighbours' without this numeric reproduction.

## Bias-correction (QM) audit
- Read the fit code first: confirm the transfer function is fitted on training-period OOF predictions only (never validation or holdout observations). Circular fit invalidates any alpha gain.
- Before reporting pre- vs post-QM numbers, re-apply the saved correctors to the CURRENT pre-QM predictions and compare with the stored `_corrected` table. If they differ, the stored table is stale and is dropped.
- Compare file mtimes of correctors vs regressors. Regressors rewritten after the correctors mean the QM was calibrated on a different model version. Refit is needed before any QM number goes to the text.
- The project metric already clips at physical_limit, so a separate clip-at-0 control is identical to pre-QM. Do not report negative predictions as a confounder for the project KGE.
- Check regressor input equivalence: `n_features_in_` on each model vs the training table width. Models trained on arrays lack `feature_names_in_`, so column order stays unverified. A re-prediction check against the stored predictions closes it.

## Environment
Load pickled regressors with the project `.venv` python, not the system python. A different scikit-learn version breaks tree models (RF, DT, GB) at unpickle.

## Reporting
Lead with the verdict, give only the numbers that decide the question, name the file written and flag what was not verified. State a blocker instead of filling it with a plausible number. Long bootstraps (45 pairs x 1000 replicates) take minutes: run them in the background from a script in a temporary folder.
