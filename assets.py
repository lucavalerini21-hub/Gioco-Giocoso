import pygame
import os

class SpriteSheet:
    def __init__(self, relative_path, frame_width, frame_height):
        # Resolve path relative to the root of the project
        script_dir = os.path.dirname(os.path.abspath(__file__))
        abs_path = os.path.join(script_dir, relative_path)

        self.sheet = pygame.image.load(abs_path).convert_alpha()
        self.frame_width = frame_width
        self.frame_height = frame_height

    def get_frames(self):
        frames = []
        rows = self.sheet.get_height() // self.frame_height
        cols = self.sheet.get_width() // self.frame_width
        for row in range(rows):
            for col in range(cols):
                rect = pygame.Rect(col * self.frame_width, row * self.frame_height,
                                   self.frame_width, self.frame_height)
                frames.append(self.sheet.subsurface(rect))
        return frames

class AssetManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(AssetManager, cls).__new__(cls)
            cls._instance.assets = {}
            cls._instance.images = {}
        return cls._instance

    def load_character(self, name, frames_dict):
        if name not in self.assets:
            self.assets[name] = {}
        for state, (fname, w, h) in frames_dict.items():
            rel_path = os.path.join("assets", "sprites", fname)
            ss = SpriteSheet(rel_path, w, h)
            self.assets[name][state] = ss.get_frames()

    def load_effect(self, name, fname, w, h):
        rel_path = os.path.join("assets", "sprites", fname)
        ss = SpriteSheet(rel_path, w, h)
        self.assets[name] = ss.get_frames()

    def get_anim(self, name, state):
        return self.assets.get(name, {}).get(state, [])

    def get_effect_frames(self, name):
        return self.assets.get(name, [])

    def get_image(self, fname):
        if fname not in self.images:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            abs_path = os.path.join(script_dir, "assets", "sprites", fname)
            if os.path.exists(abs_path):
                self.images[fname] = pygame.image.load(abs_path).convert_alpha()
            else:
                return None
        return self.images[fname]
