from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import sys
import os

# Asegurar que Airflow encuentre tu script
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from src.data_migration_flow import transform_records, validate_balances, generate_report

with DAG(
    'data_migration_financial_flow',
    start_date=datetime(2024, 1, 1),
    schedule_interval='@once',
    catchup=False
) as dag:

    task_transform = PythonOperator(
        task_id='transform_records',
        python_callable=transform_records
    )

    task_validate = PythonOperator(
        task_id='validate_balances',
        python_callable=validate_balances
    )

    task_report = PythonOperator(
        task_id='generate_report',
        python_callable=generate_report
    )

    task_transform >> task_validate >> task_report