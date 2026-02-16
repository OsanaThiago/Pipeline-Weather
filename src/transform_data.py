import pandas as pd
import json
from pathlib import Path

path_name = Path(__file__).parent.parent / 'data' / 'weather_data.json'
columns_names_to_drop = ['weather', 'sys.type']
columns_to_normalize_datetime = ['datetime', 'sunrise', 'sunset']
columns_names_to_rename = {
        "dt": "datetime",
        "id": "city_id", 
        "name": "city_name",
        "cod": "code",
        "coord.lon": "longitude",
        "coord.lat": "latitude",
        "main.temp": "temperature",
        "main.feels_like": "feels_like",
        "main.temp_min": "temp_min",
        "main.temp_max": "temp_max",
        "main.pressure": "pressure",
        "main.humidity": "humidity",
        "main.sea_level": "sea_level",
        "main.grnd_level": "grnd_level",
        "clouds.all": "clouds",                
        "sys.country": "country",                
        "sys.sunrise": "sunrise",                
        "sys.sunset": "sunset"
    }

def create_df(path_name):
    if not path_name.exists():
        raise FileNotFoundError(f'Arquivo não encontrado: {path_name}')
    
    with open(path_name) as f:
        data = json.load(f)

    df = pd.json_normalize(data)
    print('df criado')
    return df

def normalize_weather_col(df):
    df_weather = pd.json_normalize(df['weather'].apply(lambda x: x[0]))
    df_weather = df_weather.rename(columns={'id': 'weather_id'})
    df = pd.concat([df,df_weather],axis=1)
    print('weather normalizado')
    return df

def drop_cols(df, cols_names):
    df = df.drop(columns=cols_names,errors='ignore')
    print('cols dropped')
    return df

def rename_columns(df: pd.DataFrame, columns_names:dict[str, str]) -> pd.DataFrame:
    df = df.rename(columns=columns_names)
    return df 

def normalize_time(df,cols):
    for col in cols:
        df[col] = pd.to_datetime(df[col],unit='s',utc=True).dt.tz_convert('America/Sao_Paulo')
    return df


def data_transform():
    df = create_df(path_name)
    df = normalize_weather_col(df)
    df = drop_cols(df, columns_names_to_drop)
    df = rename_columns(df, columns_names_to_rename)
    df = normalize_time(df, columns_to_normalize_datetime)
    print('Transformações realizadas!')

    return df