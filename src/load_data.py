import pandas as pd
import os
from sqlalchemy import create_engine, URL
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent.parent / "config" / ".env"
load_dotenv(env_path)

user = os.getenv('user')
password = os.getenv('password')
database = os.getenv('database')
host='localhost'

def get_engine():
    url = URL.create(
        drivername="postgresql+psycopg2",
        username=user,
        password=password,
        host=host,
        port=5432,
        database=database
    )
    return create_engine(url)

engine = get_engine()

def load_weather_data(table_name,df):
    df.to_sql(name=table_name,con=engine,if_exists='append',index=False)
    check = pd.read_sql(f'Select * from {table_name}',con=engine)
    print(f'qtt {len(check)}')