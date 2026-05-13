import pygame
import math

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
        self.anim_timer = 0
        self.pos = (0, 0)

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp < 0: self.hp = 0
        self.anim_state = "HURT"
        self.anim_timer = 30

    def update_anim(self):
        if self.anim_timer > 0:
            self.anim_timer -= 1
            if self.anim_timer <= 0:
                self.anim_state = "IDLE"

    def draw(self, screen, x, y):
        self.pos = (x, y)
        color = (200, 200, 200)
        if self.id == "hero": color = (100, 100, 255)
        elif "green" in self.id: color = (100, 255, 100)

        draw_x, draw_y = x, y
        if self.anim_state == "HURT":
            draw_x += math.sin(self.anim_timer) * 5
        elif self.anim_state == "ATTACK":
            draw_x += 20 if self.id == "hero" else -20

        pygame.draw.circle(screen, color, (int(draw_x), int(draw_y)), 30)
        # HP bar
        pygame.draw.rect(screen, (255, 0, 0), (draw_x - 30, draw_y - 50, 60, 5))
        pygame.draw.rect(screen, (0, 255, 0), (draw_x - 30, draw_y - 50, 60 * (self.hp / self.max_hp), 5))

class Enemy(Character):
    def __init__(self, enemy_data):
        super().__init__(enemy_data)
        self.available_actions = enemy_data.get("actions", [])
