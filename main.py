import pygame
import sys
import random
from utils import *
from classes import Character, Enemy
from combat import CombatManager
from map import MapManager

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(DataLoader.get_text("TITLE"))
        self.clock = pygame.time.Clock()
        self.state = "MAIN_MENU"
        self.player = None
        self.combat_mgr = None
        self.map_mgr = None
        self.running = True

    def run(self):
        while self.running:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False

                if self.state == "MAIN_MENU":
                    if event.type == pygame.KEYDOWN:
                        self.state = "CLASS_SELECTION"

                elif self.state == "CLASS_SELECTION":
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_1: self.init_player("adventurer")
                        elif event.key == pygame.K_2: self.init_player("warrior")
                        elif event.key == pygame.K_3: self.init_player("knight")
                        elif event.key == pygame.K_4: self.init_player("tsyr")

                elif self.state == "COMBAT":
                    if self.combat_mgr.state == "WIN":
                        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                             self.state = "EXPLORATION"
                             self.player.hp = self.player.max_hp # Heal after win for testing

                elif self.state == "GAME_OVER":
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_r: self.state = "MAIN_MENU"
                        elif event.key == pygame.K_q: self.running = False

            self.update(events)
            self.draw()
            pygame.display.flip()
            self.clock.tick(FPS)
        pygame.quit()
        sys.exit()

    def init_player(self, class_id):
        data = DataLoader.get_class(class_id)
        self.player = Character(data)
        self.map_mgr = MapManager(self.player)
        self.state = "EXPLORATION"

    def start_battle(self):
        enemy_data = DataLoader.get_enemy(random.choice(["slime", "goblin"]))
        enemy = Enemy(enemy_data)
        self.combat_mgr = CombatManager(self.player, enemy)
        self.state = "COMBAT"

    def update(self, events):
        if self.state == "EXPLORATION":
            self.map_mgr.update(events)
            if self.map_mgr.trigger_battle:
                self.start_battle()
                self.map_mgr.trigger_battle = False

        elif self.state == "COMBAT":
            self.combat_mgr.update(events)
            if self.combat_mgr.state == "LOSE":
                self.state = "GAME_OVER"

    def draw(self):
        self.screen.fill(BLACK)

        if self.state == "MAIN_MENU":
            draw_text(self.screen, DataLoader.get_text("TITLE"), (WIDTH//2, HEIGHT//2 - 50), size=48, center=True)
            draw_text(self.screen, DataLoader.get_text("START"), (WIDTH//2, HEIGHT//2 + 50), center=True)

        elif self.state == "CLASS_SELECTION":
            draw_text(self.screen, DataLoader.get_text("SELECT_CLASS"), (WIDTH//2, 50), size=36, center=True)
            classes = DataLoader.load_data()["classes"]
            for i, cl in enumerate(classes):
                draw_text(self.screen, f"{i+1}. {cl['name']} (HP: {cl['hp']}, MP: {cl['mp']}, ATK: {cl['atk']})", (WIDTH//2, 150 + i * 50), center=True)

        elif self.state == "EXPLORATION":
            self.map_mgr.draw(self.screen)

        elif self.state == "COMBAT":
            self.combat_mgr.draw(self.screen)

        elif self.state == "GAME_OVER":
            draw_text(self.screen, DataLoader.get_text("GAME_OVER"), (WIDTH//2, HEIGHT//2 - 50), size=64, color=RED, center=True)
            draw_text(self.screen, DataLoader.get_text("RETRY"), (WIDTH//2, HEIGHT//2 + 50), center=True)
            draw_text(self.screen, DataLoader.get_text("QUIT"), (WIDTH//2, HEIGHT//2 + 100), center=True)

if __name__ == "__main__":
    game = Game()
    game.run()
