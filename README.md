# NYC Taxi × Python + DuckDB

An exercise project: one month of NYC yellow taxi trip records, aggregated and verified with Python and DuckDB.

## Fixed conditions

- Data: NYC TLC official yellow taxi trip records, October 2026, plus the taxi zone lookup table
- Tools: Python + DuckDB. No additional libraries
- Architecture: Bronze (raw data, never modified) → Silver (typed, anomaly flags, nothing deleted) → Gold (aggregates)
- Questions: four fixed questions (see `docs/assignment.md`)
- Prohibited: maps, dashboards, machine learning

## Usage

```bash
pip install duckdb
python src/fetch_data.py
```

The data is official NYC TLC open data, free and without an account.
Downloaded files go to data/bronze/ and are not included in the repository.

## Workflow

For each question, leave a memo in memo/ with a one-line prediction, the SQL, the result, and a verdict.
One question per session; no daily quota.
