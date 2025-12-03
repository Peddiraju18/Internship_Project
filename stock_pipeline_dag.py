from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from fetch_stock_data import main

with DAG("stock_pipeline", start_date=datetime(2023,1,1), schedule="@daily", catchup=False) as dag:
    PythonOperator(task_id="fetch_store", python_callable=main)
