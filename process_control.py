import json
from basic_simu import generate_list,find_all_dichotomy,find_all_dorfman
import os

STATE_FILE = "simu.jsonl"
def save_data(index,population,probability,dichotomy_list,dorfman_list,dichotomy_mean,dorfman_mean,dichotomy_var,dorfman_var):
    with open(STATE_FILE,'a',encoding='utf-8') as f:
        json_line =json.dumps({
            "index": index,
            "population": population,
            "probability": probability,
            "dichotomy_list": dichotomy_list,
            "dorfman_list": dorfman_list,
            "dichotomy_mean": dichotomy_mean,
            "dorfman_mean": dorfman_mean,
            "dichotomy_var": dichotomy_var,
            "dorfman_var": dorfman_var
        })
        f.write(json_line+'\n')
def load_data():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                last_line = line
            last_data = json.loads(last_line)["index"]
            return last_data
    return 0