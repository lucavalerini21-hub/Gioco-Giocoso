import json
import os

class DataLoader:
    _data = None

    @staticmethod
    def load_data(filepath="data.json"):
        if DataLoader._data is None:
            # Use absolute path relative to the script's directory
            script_dir = os.path.dirname(os.path.abspath(__file__))
            abs_path = os.path.join(script_dir, filepath)
            with open(abs_path, 'r', encoding='utf-8') as f:
                DataLoader._data = json.load(f)
        return DataLoader._data

    @staticmethod
    def get_character(char_id):
        data = DataLoader.load_data()
        for char in data.get("characters", []):
            if char["id"] == char_id:
                return char
        return None

    @staticmethod
    def get_enemy(enemy_id):
        data = DataLoader.load_data()
        for enemy in data.get("enemies", []):
            if enemy["id"] == enemy_id:
                return enemy
        return None

    @staticmethod
    def get_action(action_id):
        data = DataLoader.load_data()
        for action in data.get("actions", []):
            if action["id"] == action_id:
                return action
        return None
