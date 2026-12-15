from datetime import datetime
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine
from airflow import DAG
from airflow.operators.python import PythonOperator

def load_orders():
    path = Path("/opt/airflow/data/orders_raw.csv")
    if not path.exists():
        raise FileNotFoundError("Generate data/orders_raw.csv on host first.")
    df = pd.read_csv(path)
    required = {"order_id", "customer_id", "order_date", "amount"}
    if required - set(df.columns):
        raise ValueError(f"Missing columns: {required - set(df.columns)}")
    engine = create_engine("postgresql+psycopg2://dataeng:dataeng123@postgres:5432/dataeng")
    df.to_sql("orders_raw", engine, if_exists="replace", index=False)

with DAG("orders_csv_to_postgres", start_date=datetime(2026,1,1), schedule=None, catchup=False) as dag:
    load = PythonOperator(task_id="extract_validate_load", python_callable=load_orders)
