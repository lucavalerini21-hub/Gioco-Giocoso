import pygame
import random
from utils import *

class MapManager:
    def __init__(self, player):
        self.player = player
        self.enemy_rect = pygame.Rect(600, 100, 64, 64)
        self.trigger_battle = False
        self.steps_since_encounter = 0
        self.bg = AssetManager().get_image("title_screen.png", (WIDTH, HEIGHT))

    def update(self, events):
        keys = pygame.key.get_pressed()
        dx, dy = 0, 0
        if keys[pygame.K_LEFT]: dx = -1
        if keys[pygame.K_RIGHT]: dx = 1
        if keys[pygame.K_UP]: dy = -1
        if keys[pygame.K_DOWN]: dy = 1

        if dx != 0 or dy != 0:
            self.player.move(dx, dy)
            self.steps_since_encounter += 1
            if self.steps_since_encounter > 100: # Every ~100 frames of movement
                if random.random() < 0.01: # 1% chance per frame
                    self.trigger_battle = True
                    self.steps_since_encounter = 0

        if self.player.rect.colliderect(self.enemy_rect):
            self.trigger_battle = True

    def draw(self, screen):
        screen.blit(self.bg, (0, 0))

        # Draw static enemy
        pygame.draw.rect(screen, RED, self.enemy_rect)
        draw_text(screen, "BOSS", (self.enemy_rect.x, self.enemy_rect.y - 20), size=18, color=BLACK)

        # Draw player
        screen.blit(self.player.image, self.player.rect)

        draw_text(screen, "Usa le frecce per muoverti. Tocca il quadrato rosso o cammina per combattere.", (10, 10), size=18, color=BLACK)
