import pygame
import math
from assets import AssetManager
from settings import *

class Character(pygame.sprite.Sprite):
    def __init__(self, char_data, groups):
        super().__init__(groups)
        self.id = char_data["id"]
        self.name_key = char_data["name"]
        self.hp = char_data["hp"]
        self.max_hp = char_data["hp"]
        self.mp = char_data["mp"]
        self.max_mp = char_data["mp"]
        self.strength = char_data["strength"]
        self.speed = char_data["speed"]
        self.status_effects = []
        self.inventory = []

        # Animation
        self.asset_name = "warrior" if self.id == "hero" else "archer"
        if "green" in self.id: self.asset_name = "warrior"

        self.status = "IDLE"
        self.frame_index = 0
        self.animation_speed = 0.15

        # Initial image
        self.frames = AssetManager().get_anim(self.asset_name, self.status)
        self.image = self.frames[self.frame_index] if self.frames else pygame.Surface((32, 32))
        self.rect = self.image.get_rect()
        self.pos = pygame.math.Vector2(0, 0)

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp < 0: self.hp = 0
        self.status = "HURT"
        self.frame_index = 0

    def animate(self):
        self.frames = AssetManager().get_anim(self.asset_name, self.status)
        if not self.frames: return

        self.frame_index += self.animation_speed
        if self.frame_index >= len(self.frames):
            if self.status in ["ATTACK", "HURT"]:
                self.status = "IDLE"
            self.frame_index = 0

        sprite = self.frames[int(self.frame_index)]
        if self.id != "hero":
            sprite = pygame.transform.flip(sprite, True, False)
        self.image = sprite

    def update(self):
        self.animate()
        self.rect.center = self.pos

    def draw(self, screen, x, y):
        self.pos = pygame.math.Vector2(x, y)
        self.update() # Update rect and image before drawing
        screen.blit(self.image, self.rect)
        self.draw_ui(screen)

    def draw_ui(self, screen):
        # HP bar
        pygame.draw.rect(screen, (255, 0, 0), (self.rect.centerx - 30, self.rect.top - 20, 60, 5))
        pygame.draw.rect(screen, (0, 255, 0), (self.rect.centerx - 30, self.rect.top - 20, 60 * (self.hp / self.max_hp), 5))

class Enemy(Character):
    def __init__(self, enemy_data, groups):
        super().__init__(enemy_data, groups)
        self.available_actions = enemy_data.get("actions", [])
