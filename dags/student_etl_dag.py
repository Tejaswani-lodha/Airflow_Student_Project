
from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "tejaswani",
    "retries": 1,
}

with DAG(
    dag_id="student_etl_pipeline",
    default_args=default_args,
    description="Student ETL Pipeline using Python and PostgreSQL",
    start_date=datetime(2026, 12, 1),
    schedule=None,
    catchup=False,
    tags=["ETL", "PostgreSQL", "Students"],
) as dag:

    extract = BashOperator(
        task_id="extract_data",
        bash_command="/mnt/c/Users/gb/Desktop/Airflow_Student_Project/airflow_venv/bin/python /mnt/c/Users/gb/Desktop/Airflow_Student_Project/scripts/extract.py",
    )

    transform = BashOperator(
        task_id="transform_data",
        bash_command="/mnt/c/Users/gb/Desktop/Airflow_Student_Project/airflow_venv/bin/python /mnt/c/Users/gb/Desktop/Airflow_Student_Project/scripts/transform.py",
    )

    load = BashOperator(
        task_id="load_data",
        bash_command="/mnt/c/Users/gb/Desktop/Airflow_Student_Project/airflow_venv/bin/python /mnt/c/Users/gb/Desktop/Airflow_Student_Project/scripts/load.py",
    )

    extract >> transform >> load
