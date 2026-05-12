import pygame
import random
from ui import MenuBox
from data import ITEMS

class CombatSystem:
    def __init__(self, player_stats, enemies, language_dict):
        self.player_stats = player_stats
        self.enemies = enemies
        self.text = language_dict
        self.state = "PLAYER_TURN"
        self.log = []
        self._init_menu()

    def _init_menu(self):
        punta = MenuBox((200, 300, 150, 40), "Punta", [
            MenuBox((360, 300, 150, 40), "Matita"),
            MenuBox((360, 350, 150, 40), "Compasso")
        ])
        contundente = MenuBox((200, 350, 150, 40), "Contundente", [
            MenuBox((360, 400, 150, 40), "Diario"),
            MenuBox((360, 450, 150, 40), "Righello")
        ])

        item_boxes = []
        for i, item_name in enumerate(self.player_stats["inventory"]):
            item_boxes.append(MenuBox((200, 300 + i * 45, 150, 40), item_name))

        self.menu = [
            MenuBox((50, 300, 140, 40), self.text["attack"], [punta, contundente]),
            MenuBox((50, 350, 140, 40), self.text["items"], item_boxes),
            MenuBox((50, 400, 140, 40), self.text["defend"]),
            MenuBox((50, 450, 140, 40), self.text["run"])
        ]

    def use_item(self, item_name):
        if item_name in ITEMS:
            effect = ITEMS[item_name]
            if "hp" in effect:
                self.player_stats["hp"] = min(self.player_stats["max_hp"], self.player_stats["hp"] + effect["hp"])
                self.log.append(f"Usato {item_name}: +{effect['hp']} HP")
            if "mp" in effect:
                self.player_stats["mp"] = min(self.player_stats["max_mp"], self.player_stats["mp"] + effect["mp"])
                self.log.append(f"Usato {item_name}: +{effect['mp']} MP")
            if "cure" in effect:
                if effect["cure"] in self.player_stats["status"]:
                    self.player_stats["status"].remove(effect["cure"])
                    self.log.append(f"{item_name} ha curato {effect['cure']}")

            if item_name in self.player_stats["inventory"]:
                self.player_stats["inventory"].remove(item_name)
            self._init_menu()
            self.state = "ACTION"

    def update(self, events):
        if self.state == "PLAYER_TURN":
            if "TOSSE" in self.player_stats["status"]:
                self.player_stats["hp"] -= 5
                self.log.append("Mena tossisce (-5 HP)")

            for event in events:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if "MAL_DI_TESTA" in self.player_stats["status"]:
                        if random.random() < 0.2:
                            self.log.append("Mena è confuso!")
                            self.state = "ACTION"
                            return

                    for box in self.menu:
                        clicked, action = box.handle_click(event.pos, self.menu)
                        if clicked:
                            if action:
                                if action in ITEMS:
                                    self.use_item(action)
                                else:
                                    if self.enemies:
                                        target = self.enemies[0]
                                        target["hp"] -= 20
                                        self.log.append(f"Mena usa {action} su {target['name']}! (20 dmg)")
                                        if target["hp"] <= 0:
                                            self.log.append(f"{target['name']} sconfitto!")
                                            self.enemies.pop(0)
                                    self.state = "ACTION"
                            return

        elif self.state == "ACTION":
            if not self.enemies:
                self.state = "WIN"
            else:
                self.state = "ENEMY_TURN"
        elif self.state == "ENEMY_TURN":
            if self.enemies:
                attacker = random.choice(self.enemies)
                dmg = random.randint(5, 15)
                self.player_stats["hp"] -= dmg
                self.log.append(f"{attacker['name']} attacca! ({dmg} dmg)")
            self.state = "PLAYER_TURN"

            if self.player_stats["hp"] <= 0:
                self.state = "LOSE"

    def draw(self, screen):
        for box in self.menu:
            box.draw(screen)

        font = pygame.font.SysFont("comicsansms", 20)
        for i, entry in enumerate(self.log[-5:]):
            log_surf = font.render(entry, True, (0, 0, 0))
            screen.blit(log_surf, (600, 300 + i * 25))

        hp_surf = font.render(f"HP: {self.player_stats['hp']}/{self.player_stats['max_hp']}", True, (255, 0, 0))
        status_txt = ", ".join(self.player_stats["status"])
        status_surf = font.render(f"Status: {status_txt}", True, (0, 0, 0))
        screen.blit(hp_surf, (50, 50))
        screen.blit(status_surf, (50, 80))

        for i, enemy in enumerate(self.enemies):
            en_surf = font.render(f"{enemy['name']} HP: {enemy['hp']}", True, (0, 0, 0))
            screen.blit(en_surf, (700, 50 + i * 30))
