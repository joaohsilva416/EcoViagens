import json
from db.connection import postgres_connector
from pathlib import Path
from datetime import datetime

def insert_feriados():
    conn = postgres_connector()

    if conn is None:
        raise ValueError("Unable to connect")
    
    cur = conn.cursor()

    base_dir = Path(__file__).resolve().parent.parent
    destination_folder = base_dir / "data"
    prefix = "feriados_"
    files = list(destination_folder.glob(f"{prefix}*"))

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
