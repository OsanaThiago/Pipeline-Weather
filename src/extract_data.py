import os 
import json
import requests
import logging
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent.parent / "config" / ".env"
load_dotenv(env_path)

key = os.getenv("API_KEY")
url = f'https://api.openweathermap.org/data/2.5/weather?q=Salvador,BR&units=metric&appid={key}'

def extract_weather(url:str) -> list:
    response = requests.get(url)
    data = response.json()

    if response.status_code != 200:
        logging.error("Erro no requisição")
        return []
    
    if not data:
        logging.warning("Sem dados")
        return []
    
    path_data = Path('data/weather_data.json')
    path_data.parent.mkdir(parents=True,exist_ok=True)

    with open (path_data, 'w') as f:
        json.dump(data, f)
        print(f'Arquivo salvo em: {path_data}')
    
    return data