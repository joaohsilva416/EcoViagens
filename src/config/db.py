import psycopg2
import os
import logging
from dotenv import load_dotenv

load_dotenv()

def postgres_connector():
    """
    Function to connect with the PostgreSQL database
    You'll need to structure your credentials in a .env file
    for this script work correctly.
    """
    dbname = os.getenv("POSTGRES_DB")
    user = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")
    host = os.getenv("POSTGRES_HOST")
    port = os.getenv("POSTGRES_PORT")

    try:
        conn = psycopg2.connect(dbname=dbname, user=user, password=password, host=host, port=port)
        return conn
    except psycopg2.OperationalError as e:
        logging.error(f'Unable to connect: {e}')
        return None
