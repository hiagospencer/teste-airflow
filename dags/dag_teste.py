from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

# Função Python que será executada pela DAG
def minha_funcao():
    print("🚀 Airflow está funcionando corretamente!")

# Definição da DAG
with DAG(
    dag_id="dag_teste_airflow",
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,  # Executa somente quando acionada manualmente
    catchup=False,           # Não executa tarefas passadas
    tags=["teste", "exemplo"]
) as dag:

    tarefa_teste = PythonOperator(
        task_id="tarefa_print",
        python_callable=minha_funcao
    )
