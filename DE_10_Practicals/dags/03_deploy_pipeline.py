from datetime import datetime
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine
from airflow import DAG
from airflow.operators.python import PythonOperator

def publish():
    p=Path("/opt/airflow/data/orders_raw.csv")
    df=pd.read_csv(p).drop_duplicates(subset=["order_id"])
    df["order_date"]=pd.to_datetime(df["order_date"],errors="coerce")
    df["amount"]=pd.to_numeric(df["amount"],errors="coerce")
    df=df.dropna(subset=["order_id","customer_id","order_date","amount"])
    df=df[df.amount>0]
    engine=create_engine("postgresql+psycopg2://dataeng:dataeng123@postgres:5432/dataeng")
    df.to_sql("orders_published",engine,if_exists="replace",index=False)
    print("Published rows:",len(df))

with DAG("deploy_orders_pipeline",start_date=datetime(2026,1,1),schedule=None,catchup=False) as dag:
    PythonOperator(task_id="validate_and_publish",python_callable=publish)
