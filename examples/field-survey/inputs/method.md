# Method (fictional)

This is a made-up project used only to demonstrate the academic-figures skill.

## 3.2 Record processing

Each field survey produces one batch, stored as a CSV file of observation records. The pipeline handles every batch in three steps.

1. **Load.** Read the batch file from `data/raw/<batch>.csv`.
2. **Field check.** A record passes when all required fields are present: `site_id`, `date`, `species` and `observer`. Records that pass go to cleaning. Records that fail are written to a missing-fields list, `data/missing/<batch>.csv`, for the survey team to fix by hand.
3. **Clean.** Trim whitespace, convert dates to ISO 8601 and map species names to species codes. Write the result to `data/clean/<batch>.csv`.

## 3.3 Evaluation

For each batch we report the completeness rate: the number of records that pass the field check divided by the number of input records in that batch. Results are in `results/metrics.csv`. We compare batches A to D, collected in four survey rounds.
