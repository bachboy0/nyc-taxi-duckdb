-- Q1: Row count and period
-- Prediction: 300,000 trips

SELECT
    count(*) AS trips,
    min(tpep_pickup_datetime) AS first_pickup,
    max(tpep_pickup_datetime) AS last_pickup
FROM 'data/bronze/yellow_tripdata_2026-10.parquet';

-- How many records actually fall inside October 2026?
SELECT
    count(*) FILTER (WHERE tpep_pickup_datetime >= '2026-10-01'
                       AND tpep_pickup_datetime <  '2026-11-01') AS in_october,
    count(*) FILTER (WHERE tpep_pickup_datetime <  '2026-10-01'
                        OR tpep_pickup_datetime >= '2026-11-01') AS outside
FROM 'data/bronze/yellow_tripdata_2026-10.parquet';
