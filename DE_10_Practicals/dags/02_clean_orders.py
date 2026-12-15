from datetime import datetime
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine
from airflow import DAG
from airflow.operators.python import PythonOperator

def clean():
    src = Path("/opt/airflow/data/orders_raw.csv")
    df = pd.read_csv(src)
    df = df.drop_duplicates(subset=["order_id"])
    for c in ["city", "product", "status"]:
        df[c] = df[c].astype("string").str.strip()
    df["city"] = df["city"].str.title()
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    for c in ["quantity", "unit_price"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.dropna(subset=["order_id","customer_id","order_date","quantity","unit_price"])
    df = df[(df.quantity > 0) & (df.unit_price > 0)]
    df["amount"] = df.quantity * df.unit_price
    df.to_csv("/opt/airflow/data/orders_clean.csv", index=False)
    engine = create_engine("postgresql+psycopg2://dataeng:dataeng123@postgres:5432/dataeng")
    df.to_sql("orders_clean", engine, if_exists="replace", index=False)

with DAG("clean_orders_with_airflow", start_date=datetime(2026,1,1), schedule=None, catchup=False) as dag:
    PythonOperator(task_id="clean_and_load", python_callable=clean)
