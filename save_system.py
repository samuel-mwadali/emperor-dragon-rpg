# save and load progress
import json

def save_game(player, rooms, filename="dungeon200_save.json"):
    with open(filename, "w") as f:
        json.dump({"player": player, "rooms": rooms}, f)
    print("Progress saved!")

def load_game(filename="dungeon200_save.json"):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
        print("Save loaded!")
        return data["player"], data["rooms"]
    except FileNotFoundError:
        print("No save file found.")
        return None, None