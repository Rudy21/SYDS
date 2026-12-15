# 4. Cleaning data using Airflow
The Airflow DAG `clean_orders_with_airflow` removes duplicate order IDs, standardises text, parses dates, converts numeric columns, rejects invalid quantities/prices, recalculates amount and writes `orders_clean.csv` plus PostgreSQL table `orders_clean`. Trigger it from the Airflow UI after generating the raw CSV.
