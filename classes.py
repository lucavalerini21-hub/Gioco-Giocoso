import pygame
from utils import *

class Entity(pygame.sprite.Sprite):
    def __init__(self, data):
        super().__init__()
        self.data = data
        self.id = data["id"]
        self.name = data["name"]
        self.max_hp = data["hp"]
        self.hp = data["hp"]
        self.max_mp = data["mp"]
        self.mp = data["mp"]
        self.atk = data["atk"]
        self.dfn = data["def"]
        self.spd = data["spd"]
        self.actions = data.get("actions", [])
        self.xp = 0

        # Battle status
        self.defending = False
        self.buffs = [] # List of dicts {type, value, duration}

        self.image = pygame.Surface((64, 64))
        self.rect = self.image.get_rect()
        self.color = WHITE

    def take_damage(self, amount, damage_type="physical"):
        # Simple defense calculation
        actual_def = self.dfn
        if self.defending:
            actual_def *= 2

        for buff in self.buffs:
            if buff["type"] == "def_up":
                actual_def += 10 # Hardcoded for now

        damage = max(1, amount - actual_def)
        self.hp -= damage
        if self.hp < 0: self.hp = 0
        return damage

    def update_buffs(self):
        for buff in self.buffs[:]:
            buff["duration"] -= 1
            if buff["duration"] <= 0:
                self.buffs.remove(buff)

class Character(Entity):
    def __init__(self, class_data):
        super().__init__(class_data)
        self.color = BLUE
        self.image.fill(self.color)
        self.pos = [WIDTH // 2, HEIGHT // 2]
        self.rect.center = self.pos

    def move(self, dx, dy):
        self.pos[0] += dx * 5
        self.pos[1] += dy * 5
        # Boundaries
        self.pos[0] = max(0, min(WIDTH, self.pos[0]))
        self.pos[1] = max(0, min(HEIGHT, self.pos[1]))
        self.rect.center = self.pos

class Enemy(Entity):
    def __init__(self, enemy_data):
        super().__init__(enemy_data)
        self.color = RED
        self.image.fill(self.color)
