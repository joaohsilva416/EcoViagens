import requests
import logging
import os
from dotenv import load_dotenv

load_dotenv()

def feriados_api(year: str | None = None, url_base: str = "https://feriadosapi.com/api/v1/feriados/nacionais"):

    """
    Function to request Brazillian holidays for the FeriadosAPI
    You need to create an API Key and put it in .env
    Year must be give as a string like: "2024" or None to return years between 2010 and 2014
    """
    api_key = os.getenv("FERIADOS_API_KEY")
    try:
        if not api_key:
            raise ValueError("API Key não encontrada")
        
        headers = {"Authorization": "Bearer " + api_key}
        
        response = requests.get(url_base, params={"ano":year}, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        logging.error(f"Error: {e}")
        return None
