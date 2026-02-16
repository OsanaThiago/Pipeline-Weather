from datetime import datetime, timedelta
from airflow.decorators import dag, task
from pathlib import Path
from dotenv import load_dotenv
import sys, os
sys.path.insert(0,'/opt/airflow/src')

from extract_data import extract_weather
from transform_data import data_transform
from load_data import load_weather_data

env_path = Path(__file__).resolve().parent.parent / "config" / ".env"
load_dotenv(env_path)
key = os.getenv('API_KEY')
url = f'https://api.openweathermap.org/data/2.5/weather?q=Salvador,BR&units=metric&appid={key}'

@dag(
    dag_id='weather_pipeline',
    default_args={
        'owner':'airflow',
        "depends_on_past": False, #se importa ou n das tentativas passadas
        "retries": 2,
        "retry_delay": timedelta(minutes=5)
    },
    description="Pipeline ETL - Clima Salvador",
    schedule='0 */1 * * *',
    start_date=datetime(2026,2,14),
    catchup=False,
    tags=["Weather","ETL"]
)

def weather_pipeline():
    @task
    def extract():
        extract_weather(url)
    
    @task
    def transform():
        df = data_transform()
        df.to_parquet('/opt/airflow/data/tem_data.parquet', index=False)

    @task
    def load():
        import pandas as pd
        df = pd.read_parquet('/opt/airflow/data/tem_data.parquet')    
        load_weather_data('salvador-clima', df)

    extract() >> transform() >> load()

weather_pipeline()