import pygame
import os
import json

# Constants
WIDTH = 800
HEIGHT = 600
FPS = 60
TILESIZE = 32

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 0, 200)
GRAY = (50, 50, 50)
UI_BG = (40, 40, 40)

# Paths
DATA_FILE = "data.json"

class DataLoader:
    _data = None

    @staticmethod
    def load_data(filepath=DATA_FILE):
        if DataLoader._data is None:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            abs_path = os.path.join(script_dir, filepath)
            with open(abs_path, 'r', encoding='utf-8') as f:
                DataLoader._data = json.load(f)
        return DataLoader._data

    @staticmethod
    def get_class(class_id):
        data = DataLoader.load_data()
        for cl in data.get("classes", []):
            if cl["id"] == class_id:
                return cl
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

    @staticmethod
    def get_text(key, lang="IT"):
        data = DataLoader.load_data()
        return data.get("localization", {}).get(lang, {}).get(key, key)

class AssetManager:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(AssetManager, cls).__new__(cls)
            cls._instance.images = {}
            cls._instance.fonts = {}
        return cls._instance

    def get_image(self, name, size=None):
        if name not in self.images:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            # Fallback to creating a surface if image not found
            try:
                abs_path = os.path.join(script_dir, "assets", "sprites", name)
                if os.path.exists(abs_path):
                    img = pygame.image.load(abs_path).convert_alpha()
                    if size:
                        img = pygame.transform.scale(img, size)
                    self.images[name] = img
                else:
                    raise FileNotFoundError
            except:
                surf = pygame.Surface(size if size else (64, 64))
                surf.fill((200, 200, 200))
                self.images[name] = surf
        return self.images[name]

    def get_font(self, size=24):
        if size not in self.fonts:
            self.fonts[size] = pygame.font.SysFont("arial", size)
        return self.fonts[size]

def draw_text(screen, text, pos, size=24, color=WHITE, center=False):
    font = AssetManager().get_font(size)
    surf = font.render(text, True, color)
    rect = surf.get_rect(topleft=pos)
    if center:
        rect.center = pos
    screen.blit(surf, rect)
