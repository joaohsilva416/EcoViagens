import json
from db.connection import postgres_connector
from pathlib import Path
from datetime import datetime

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

def insert_feriados():
    prefix = "feriados_"
    files = list(DATA_DIR.glob(f"{prefix}*"))

    if not files:
        raise ValueError(f"No feriados files found in {DATA_DIR}")

    conn = postgres_connector()

    if conn is None:
        raise ValueError("Unable to connect")
    
    cur = conn.cursor()

    insert_list = []
    for file in files:
        with open(file, "r", encoding="utf-8") as file_feriado:
            feriados = json.load(file_feriado)

        ano = feriados["ano"]
        for data in feriados.get("feriados"):
            data_feriado = data.get("data")
            nome = data.get("nome")

            if data_feriado is None:
                raise ValueError("Data feriado not found")

            if nome is None:
                raise ValueError("Nome not found")

            data_obj = datetime.strptime(data_feriado, "%d/%m/%Y")
            data_formatada = data_obj.strftime("%Y-%m-%d")

            
            data_to_insert = (data_formatada, nome, ano)
            insert_list.append(data_to_insert)


    feriados_query = """
    INSERT INTO feriados (data_feriado, feriado, ano)
    VALUES (%s, %s, %s)
    ON CONFLICT DO NOTHING;
    """

    cur.executemany(feriados_query, insert_list)
    
    conn.commit()
    cur.close()
    conn.close()

def insert_weather():
    prefix = "weather_"
    files = list(DATA_DIR.glob(f"{prefix}*"))

    if not files:
        raise ValueError(f"No weather files found in {DATA_DIR}")

    conn = postgres_connector()

    if conn is None:
        raise ValueError("Unable to connect")

    cur = conn.cursor()

    
    

    most_recent = max(files, key=lambda p: p.stem)
    insert_list = []

    with open(most_recent, "r", encoding="utf-8") as file_weather:
        weather = json.load(file_weather)

    latitude = weather["latitude"]
    longitude = weather["longitude"]
    for daily_time, weather_code in zip(weather["daily"].get("time", []), weather["daily"].get("weather_code", [])):
        if daily_time is None:
            raise ValueError("Daily time not found")

        if weather_code is None:
            raise ValueError("Weather code not found")

        data_to_insert = (latitude, longitude, daily_time, weather_code)
        insert_list.append(data_to_insert)

    weather_query = """
    INSERT INTO clima (latitude, longitude, daily_time, weather_code)
    VALUES (%s, %s, %s, %s)
    ON CONFLICT DO NOTHING
    """

    cur.executemany(weather_query, insert_list)

    conn.commit()
    cur.close()
    conn.close()