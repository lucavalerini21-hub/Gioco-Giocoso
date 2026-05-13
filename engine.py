import pygame
from data_loader import DataLoader
from entities import Character, Enemy
from battle import BattleManager

class GameManager:
    def __init__(self, screen):
        self.screen = screen
        self.is_running = True
        self.state_stack = ["TITLE"]
        self.data = DataLoader.load_data("data.json")
        self.language = "IT"
        self.font = pygame.font.SysFont("comicsansms", 28)

        self.hero = Character(DataLoader.get_character("hero"))
        self.battle_mgr = None
        self.dialogue_lines = [
            "Benvenuto alla Scuola di Cavalieri, Mena.",
            "Oggi inizia la tua scalata da sfigato a leggenda.",
            "Scegli il tuo destino: Allenamento (A) o Studio (S)?"
        ]
        self.dialogue_idx = 0
        self.show_choices = False

    def get_current_state(self):
        return self.state_stack[-1] if self.state_stack else None

    def push_state(self, state):
        self.state_stack.append(state)

    def pop_state(self):
        if len(self.state_stack) > 1:
            return self.state_stack.pop()
        return None

    def change_state(self, state):
        self.state_stack = [state]

    def get_text(self, key):
        lang_data = self.data.get("localization", {}).get(self.language, {})
        return lang_data.get(key, key)

    def start_battle(self, enemy_ids):
        enemies = [Enemy(DataLoader.get_enemy(eid)) for eid in enemy_ids]
        self.battle_mgr = BattleManager(self.hero, enemies, self)
        self.push_state("BATTLE")

    def update(self, events):
        state = self.get_current_state()
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if state == "TITLE":
                    self.change_state("EXPLORATION")
                elif state == "EXPLORATION":
                    if self.dialogue_idx < len(self.dialogue_lines) - 1:
                        self.dialogue_idx += 1
                        if self.dialogue_idx == len(self.dialogue_lines) - 1:
                            self.show_choices = True
                    elif self.show_choices:
                        # Simple click regions for A or S
                        x, y = event.pos
                        if 100 < x < 300 and 400 < y < 450: # Allenamento
                            self.hero.strength += 5
                            self.start_battle(["enemy_gray"])
                            self.show_choices = False
                        elif 400 < x < 600 and 400 < y < 450: # Studio
                            self.hero.mp += 20
                            self.start_battle(["green_axe"])
                            self.show_choices = False
                elif state == "BATTLE":
                    if self.battle_mgr.state == "WIN" or self.battle_mgr.state == "LOSE":
                        self.pop_state()

        if state == "BATTLE" and self.battle_mgr:
            self.battle_mgr.update(events)

    def draw(self):
        self.screen.fill((30, 30, 40))
        state = self.get_current_state()
        if state == "TITLE":
            text = self.font.render(self.get_text("TITLE_START"), True, (255, 255, 255))
            self.screen.blit(text, (350, 350))
        elif state == "EXPLORATION":
            # Draw dialogue box
            pygame.draw.rect(self.screen, (255, 255, 255), (50, 300, 924, 200))
            pygame.draw.rect(self.screen, (0, 0, 0), (50, 300, 924, 200), 4)
            line = self.font.render(self.dialogue_lines[self.dialogue_idx], True, (0, 0, 0))
            self.screen.blit(line, (100, 350))

            if self.show_choices:
                a_btn = self.font.render("[A] Allenamento (+STR)", True, (0, 0, 255))
                s_btn = self.font.render("[S] Studio (+MP)", True, (255, 0, 0))
                self.screen.blit(a_btn, (100, 410))
                self.screen.blit(s_btn, (400, 410))
            else:
                hint = self.font.render("Click per continuare...", True, (100, 100, 100))
                self.screen.blit(hint, (600, 450))

        elif state == "BATTLE" and self.battle_mgr:
            self.battle_mgr.draw(self.screen)
