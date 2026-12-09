import json
import logging
from pathlib import Path

def write_json(name, file):
    
    base_dir = Path(__file__).resolve().parent.parent
    destination_folder = base_dir / "data"
    destination_folder.mkdir(parents=True, exist_ok=True)
    arquive_path = destination_folder / name

    try:
        with open(arquive_path, "w", encoding="utf-8") as json_file:
            json.dump(file, json_file, ensure_ascii=False, indent=4)
    except (TypeError, OSError) as e:
        logging.error(f"Error: {e}")