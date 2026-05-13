import pygame
import random
from utils import *

class CombatManager:
    def __init__(self, player, enemy):
        self.player = player
        self.enemy = enemy
        self.state = "PLAYER_TURN" # PLAYER_TURN, ENEMY_TURN, ANIMATION, WIN, LOSE
        self.log = "Battaglia iniziata!"
        self.menu_options = self.player.actions
        self.selected_idx = 0
        self.message_timer = 0
        self.xp_earned = enemy.data.get("xp", 20)
        self.last_actor = None
        self.bg = AssetManager().get_image("battle_screen.png", (WIDTH, HEIGHT))

    def update(self, events):
        if self.state == "PLAYER_TURN":
            for event in events:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.selected_idx = (self.selected_idx - 1) % len(self.menu_options)
                    elif event.key == pygame.K_DOWN:
                        self.selected_idx = (self.selected_idx + 1) % len(self.menu_options)
                    elif event.key == pygame.K_RETURN:
                        self.execute_player_action(self.menu_options[self.selected_idx])

        elif self.state == "ENEMY_TURN":
            if self.message_timer == 0:
                self.execute_enemy_action()

        if self.message_timer > 0:
            self.message_timer -= 1
            if self.message_timer == 0:
                if self.enemy.hp <= 0:
                    self.state = "WIN"
                    self.player.xp += self.xp_earned
                elif self.player.hp <= 0:
                    self.state = "LOSE"
                elif self.state == "ANIMATION":
                    if self.last_actor == "player":
                        self.state = "ENEMY_TURN"
                    else:
                        self.state = "PLAYER_TURN"

    def execute_player_action(self, action_id):
        action = DataLoader.get_action(action_id)
        cost = action.get("cost", 0)

        if self.player.mp < cost:
            self.log = "MP insufficienti!"
            return

        self.player.mp -= cost
        self.player.defending = False # Reset defense at start of turn

        if action.get("type") in ["physical", "magical"]:
            dmg = int(self.player.atk * action["damage"])
            dealt = self.enemy.take_damage(dmg)
            self.log = f"Hai usato {action['name']}! Inflitti {dealt} danni."

        if action.get("type") == "buff" or "effect" in action:
            self.player.buffs.append({"type": action["effect"], "duration": action["duration"]})
            if action.get("type") == "buff":
                self.log = f"Hai usato {action['name']}!"

        if action.get("type") == "defend":
            self.player.defending = True
            self.log = "Ti stai difendendo."

        if action.get("is_item_menu"):
            # Use first available item from data.json for simplicity
            items = DataLoader.load_data().get("items", [])
            if items:
                item = items[0]
                self.player.hp = min(self.player.max_hp, self.player.hp + item.get("heal", 0))
                self.log = f"Hai usato {item['name']}! +{item['heal']} HP."
            else:
                self.log = "Non hai oggetti!"

        self.last_actor = "player"
        self.state = "ANIMATION"
        self.message_timer = 90
        self.player.update_buffs()

    def execute_enemy_action(self):
        # Simple AI
        dmg = self.enemy.atk
        if self.enemy.hp < self.enemy.max_hp * 0.3:
             dmg = int(dmg * 1.5)
             self.log = f"{self.enemy.name} usa un colpo disperato!"
        else:
             self.log = f"{self.enemy.name} attacca!"

        dealt = self.player.take_damage(dmg)
        self.log += f" Subiti {dealt} danni."

        self.last_actor = "enemy"
        self.state = "ANIMATION"
        self.message_timer = 90
        self.enemy.update_buffs()

    def draw(self, screen):
        # Background
        screen.blit(self.bg, (0, 0))

        # Player and Enemy (rectangles)
        pygame.draw.rect(screen, BLUE, (100, 250, 100, 100))
        pygame.draw.rect(screen, RED, (600, 100, 100, 100))

        # UI - Player Stats
        draw_text(screen, f"Player HP: {self.player.hp}/{self.player.max_hp}", (50, 400), color=BLACK)
        draw_text(screen, f"Player MP: {self.player.mp}/{self.player.max_mp}", (50, 430), color=BLACK)
        draw_text(screen, f"Player XP: {self.player.xp}", (50, 460), color=BLACK)

        # UI - Enemy Stats
        draw_text(screen, f"{self.enemy.name} HP: {self.enemy.hp}/{self.enemy.max_hp}", (550, 50), color=BLACK)

        if self.state == "WIN":
            pygame.draw.rect(screen, BLACK, (200, 200, 400, 200))
            draw_text(screen, "VITTORIA!", (WIDTH//2, 250), size=48, color=GREEN, center=True)
            draw_text(screen, f"XP guadagnati: {self.xp_earned}", (WIDTH//2, 320), center=True)
            draw_text(screen, "Premi INVIO per tornare alla mappa", (WIDTH//2, 360), size=18, center=True)
        elif self.state == "PLAYER_TURN":
            pygame.draw.rect(screen, UI_BG, (400, 350, 350, 200))
            for i, action_id in enumerate(self.menu_options):
                action = DataLoader.get_action(action_id)
                color = GREEN if i == self.selected_idx else WHITE
                draw_text(screen, action["name"], (420, 370 + i * 30), color=color)

        # UI - Log
        if self.state != "WIN":
            pygame.draw.rect(screen, BLACK, (50, 500, 700, 50))
            draw_text(screen, self.log, (70, 510))
