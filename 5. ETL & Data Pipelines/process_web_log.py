# Import required modules
from airflow.decorators import dag, task
from datetime import timedelta
from airflow.utils.dates import days_ago
import os

# -------------------- Default Arguments --------------------
default_args = {
    'owner': 'Abdullah',
    'email': ['abdullahelsaid247@gmail.com'],
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5)
}


# -------------------- DAG Definition --------------------
@dag(
    dag_id="process_web_log_taskflow",
    default_args=default_args,
    description="ETL pipeline using TaskFlow API",
    schedule_interval=timedelta(days=1),
    start_date=days_ago(1),
    catchup=False
)
def process_web_log():

    # -------------------- Extract Task --------------------
    @task
    def extract():
        """
        Extract IP addresses from access log file.
        """
        input_path = "../accesslog.txt"
        output_path = "../extracted_data.txt"

        os.system(f'cut -d" " -f1 {input_path} > {output_path}')

        return output_path


    # -------------------- Transform Task --------------------
    @task
    def transform(input_path: str):
        
        output_path = "../transformed_data.txt"

        os.system(f'sed "/198.46.149.143/d" {input_path} > {output_path}')

        return output_path


    # -------------------- Load Task --------------------
    @task
    def load(input_path: str):
      
        output_file = "weblog.tar"

        os.system(f'tar cvf {output_file} {input_path}')

        return output_file


    # -------------------- Task Pipeline --------------------
    extracted_file = extract()
    transformed_file = transform(extracted_file)
    load(transformed_file)


# Instantiate DAG
dag = process_web_log()