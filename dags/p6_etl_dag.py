from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {"owner": "you"}

with DAG(
    dag_id="p6_end_to_end_etl",
    default_args=default_args,
    start_date=datetime(2026, 1, 1),
    schedule_interval=None,  
    catchup=False,
    tags=["project6", "etl", "postgres"],
) as dag:

    create_tables = BashOperator(
        task_id="create_tables",
        bash_command=(
            "PGPASSWORD=pipeline_pass psql "
            "-h postgres -U pipeline_user -d pipeline_db "
            "-f /opt/airflow/sql/01_create_tables_postgres.sql"
        ),
    )

    load_csv = BashOperator(
        task_id="load_csv_to_postgres",
        bash_command="env | grep PG_ && python /opt/airflow/python/01_load_to_postgres.py",
        env={
            "PG_HOST": "postgres",
            "PG_PORT": "5432",
            "PG_DB": "pipeline_db",
            "PG_USER": "pipeline_user",
            "PG_PASS": "pipeline_pass",
        },
    )

    transform_views = BashOperator(
        task_id="transform_views",
        bash_command=(
            "PGPASSWORD=pipeline_pass psql "
            "-h postgres -U pipeline_user -d pipeline_db "
            "-f /opt/airflow/sql/02_transform_views_postgres.sql"
        ),
    )

    check_counts = BashOperator(
        task_id="check_counts",
        bash_command="python /opt/airflow/python/03_check_counts_for_airflow.py",
    )

    create_tables >> load_csv >> transform_views >> check_counts