# dags/user_pipeline_dag.py
from airflow import DAG
from airflow.operators.python import PythonOperator, BranchPythonOperator
from airflow.operators.empty import EmptyOperator
from airflow.utils.dates import days_ago

from src.repositories.user_repository import fetch_users
from src.services.user_service import validate_users
from src.exceptions import UserPipelineError


default_args = {
    "owner": "airflow",
    "retries": 1,
}

with DAG(
    dag_id="user_pipeline_clean_code",
    default_args=default_args,
    start_date=days_ago(1),
    schedule_interval="@daily",
    catchup=False,
    tags=["clean-code", "example"],
) as dag:

    def extract_users(**context):
        users = fetch_users()
        context["ti"].xcom_push(key="users", value=users)

    def branch_if_users_exist(**context):
        users = context["ti"].xcom_pull(key="users")
        return "validate_users" if users else "end_pipeline"

    def validate_users_task(**context):
        users = context["ti"].xcom_pull(key="users")
        valid_users = validate_users(users)
        context["ti"].xcom_push(key="valid_users", value=valid_users)

    def persist_users(**context):
        users = context["ti"].xcom_pull(key="valid_users")
        print(f"Persistindo {len(users)} usuários válidos")

    extract = PythonOperator(
        task_id="extract_users",
        python_callable=extract_users,
    )

    branch = BranchPythonOperator(
        task_id="check_users",
        python_callable=branch_if_users_exist,
    )

    validate = PythonOperator(
        task_id="validate_users",
        python_callable=validate_users_task,
    )

    persist = PythonOperator(
        task_id="persist_users",
        python_callable=persist_users,
    )

    end = EmptyOperator(task_id="end_pipeline")

    extract >> branch
    branch >> validate >> persist >> end
    branch >> end
