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
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/fetch_data.py
```

The data is official NYC TLC open data, free and without an account.
Downloaded files go to `data/bronze/` and are not included in the repository.

### Exploring with the DuckDB CLI

For quick exploration, use the DuckDB CLI directly:

```bash
curl https://install.duckdb.org | sh
duckdb
```

```sql
DESCRIBE SELECT * FROM 'data/bronze/yellow_tripdata_2026-10.parquet';
SELECT * FROM 'data/bronze/yellow_tripdata_2026-10.parquet' LIMIT 5;
```

Exploration happens in the CLI; repeatable processing is written as Python scripts.

## Workflow

For each question, leave a memo in `memo/` with a one-line prediction, the SQL, the result, and a verdict.
One question per session; no daily quota.
