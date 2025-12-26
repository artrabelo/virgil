import os
import json
import logging

def file_exists(fp):
    if os.path.exists(fp) and os.path.isfile(fp):
        return True

def write_data(fp, data):
    with open(fp, "w") as json_file:
        json.dump(data, json_file, indent=4)

def load_data(fp):
    try:
        with open(fp, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError as e:
        logging.error(e)
        return {}