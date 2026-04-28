import json
import os

LEADERBOARD_FILE = "leaderboard.json"
SETTINGS_FILE = "settings.json"

def load_data(file, default):
    if os.path.exists(file):
        with open(file, "r") as f:
            return json.load(f)
    return default

def save_data(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)

# Лидеры
def get_top_scores():
    data = load_data(LEADERBOARD_FILE, [])
    return sorted(data, key=lambda x: x['score'], reverse=True)[:10]

def add_score(name, score):
    data = load_data(LEADERBOARD_FILE, [])
    data.append({"name": name, "score": score})
    save_data(LEADERBOARD_FILE, data)

# Настройки
def get_settings():
    default = {"sound": True, "car_color": "blue", "difficulty": "Medium"}
    return load_data(SETTINGS_FILE, default)

def save_settings(settings):
    save_data(SETTINGS_FILE, settings)