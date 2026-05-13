import pygame
import math
from assets import AssetManager

class Character:
    def __init__(self, char_data):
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

        self.anim_state = "IDLE"
        self.frame_idx = 0
        self.anim_timer = 0
        self.pos = (0, 0)

        # Asset mapping
        self.asset_name = "warrior" if self.id == "hero" else "archer"
        if "green" in self.id: self.asset_name = "warrior"

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp < 0: self.hp = 0
        self.anim_state = "HURT"
        self.anim_timer = 30

    def update_anim(self):
        self.anim_timer += 1
        frames = AssetManager().get_anim(self.asset_name, self.anim_state)
        if frames:
            # Change frame every 5 game ticks
            self.frame_idx = (self.anim_timer // 5) % len(frames)

            if self.anim_state in ["ATTACK", "HURT"] and self.frame_idx == len(frames) - 1:
                # Return to IDLE after one cycle of specific anims
                if self.anim_timer % (5 * len(frames)) == 0:
                    self.anim_state = "IDLE"
                    self.anim_timer = 0

    def draw(self, screen, x, y):
        self.pos = (x, y)
        frames = AssetManager().get_anim(self.asset_name, self.anim_state)
        if not frames:
            # Fallback to circle
            pygame.draw.circle(screen, (255, 255, 255), (x, y), 30)
        else:
            sprite = frames[self.frame_idx]
            # Mirror enemies
            if self.id != "hero":
                sprite = pygame.transform.flip(sprite, True, False)

            rect = sprite.get_rect(center=(x, y))
            screen.blit(sprite, rect)

        # HP bar
        pygame.draw.rect(screen, (255, 0, 0), (x - 30, y - 100, 60, 5))
        pygame.draw.rect(screen, (0, 255, 0), (x - 30, y - 100, 60 * (self.hp / self.max_hp), 5))

class Enemy(Character):
    def __init__(self, enemy_data):
        super().__init__(enemy_data)
        self.available_actions = enemy_data.get("actions", [])
