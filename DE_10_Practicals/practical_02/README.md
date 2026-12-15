# 2. Build a data pipeline in Airflow

Generate the dataset, start Airflow, open http://localhost:8080 (admin/admin), enable `orders_csv_to_postgres` and trigger it. DAG source: `dags/01_orders_pipeline.py`. It reads CSV, checks required columns and loads PostgreSQL table `orders_raw`.

Airflow runs inside Docker, so it connects to PostgreSQL using the Compose service hostname `postgres`, not `localhost`.
