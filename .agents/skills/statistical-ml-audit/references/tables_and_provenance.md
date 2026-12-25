# Result Tables: Missing Values, Denominators and Provenance

Read this when a table for the paper is created, regenerated or found to be wrong.

## Checks before trusting a table

- **Missing values in summary columns.** Count them and find which rows they are. Summing them as zero lowers a share; dropping them changes the sample. Recompute from the detailed columns over the full sample.
- **Denominators.** State the count behind each share: units, slots (for example 3 neighbours per unit) or events. Give the unit of each mean and median.
- **Samples.** Tables can use different samples, for example with and without units that have no event. Give the *n* and the rule of each one.
- **Total row.** It matches a weighted mean of the groups only when all rows use the same unit.
- **Two versions of the same table.** Merge them on the keys (outer, `indicator=True`) and compare the values before choosing one.
- **Explaining an old error.** Reproduce every wrong row with the suspected calculation and report how many rows match. Give one cause per column.

## Table generator

1. Keep the calculation in functions that receive data frames, and the reading and writing in a short `main()`.
2. Leave cells that do not apply empty (nullable `Int64`), not `0` and not a dash. Write the dash only in the version for readers.
3. Fix the row order and the rounding.
4. Save a `.meta.json` beside the CSV with the sample counts, the rule of each column and the SHA-256 of the inputs.
5. Assert what the caption states, for example that the groups do not overlap and add up to the total.
6. Test with small synthetic data. Mark as integration the tests that need local result files.
7. Never retype a table that a script generates.

## Sources of numbers

- Compare values, not files, after a new run: types, line endings and rounding noise differ without changing a result.
- Never write a test output over an existing result file.
- Never change an expected value to make a check pass. Find the difference in definition first.
