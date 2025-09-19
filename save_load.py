import os, sys, json, hashlib
from tkinter import messagebox
from time import time

def get_game_folder():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    else:
        return os.path.dirname(os.path.abspath(__file__))

SAVE_FILE = os.path.join(get_game_folder(), 'virus_aka_dont_tuch.json')

def generate_hash(data):
    raw_json = json.dumps(data, sort_keys=True)
    return hashlib.sha256(raw_json.encode()).hexdigest()

def save(save_data):
    data_hash = generate_hash(save_data)

    save_object = {
        "data": save_data,
        "hash": data_hash
    }

    with open(SAVE_FILE, 'w') as f:
        json.dump(save_object, f)

def load(DEFULT_DATA):
    if not os.path.exists(SAVE_FILE):
        return DEFULT_DATA

    try:
        with open(SAVE_FILE, 'r') as f:
            save_object = json.load(f)

        data = save_object.get("data")
        saved_hash = save_object.get("hash")

# TODO: add so it works if i update variable names so save files are safer between versions

        if generate_hash(data) != saved_hash:
            messagebox.showwarning("=_=", "th   e save file \nhas been tamperd with\njust gonna reset your data real quick.....")
            return DEFULT_DATA
        return data

    except Exception as e:
        return DEFULT_DATA