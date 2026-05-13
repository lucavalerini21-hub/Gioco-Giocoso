import pygame
from data_loader import DataLoader
from entities import Character, Enemy
from battle import BattleManager
from assets import AssetManager

class GameManager:
    def __init__(self, screen):
        self.screen = screen
        self.is_running = True
        self.state_stack = ["TITLE"]
        self.data = DataLoader.load_data("data.json")
        self.language = "IT"

        # Try a few fonts for cross-platform compatibility
        font_names = ["comicsansms", "arial", "freesans"]
        self.font = None
        for name in font_names:
            try:
                self.font = pygame.font.SysFont(name, 28)
                break
            except:
                continue
        if not self.font:
            self.font = pygame.font.Font(None, 28)

        self.init_assets()

        self.hero = Character(DataLoader.get_character("hero"))
        self.battle_mgr = None
        self.dialogue_lines = [
            "Benvenuto alla Scuola di Cavalieri, Mena.",
            "Oggi inizia la tua scalata da sfigato a leggenda.",
            "Scegli il tuo destino: Allenamento (A) o Studio (S)?"
        ]
        self.dialogue_idx = 0
        self.show_choices = False

    def init_assets(self):
        am = AssetManager()
        # Load Warrior
        am.load_character("warrior", {
            "IDLE": ("Warrior_Idle.png", 192, 192),
            "RUN": ("Warrior_Run.png", 192, 192),
            "ATTACK": ("Warrior_Attack1.png", 192, 192),
            "HURT": ("Warrior_Attack2.png", 192, 192), # Using Attack2 as hurt for now or visual variety
        })
        # Load Archer
        am.load_character("archer", {
            "IDLE": ("Archer_Idle.png", 192, 192),
            "RUN": ("Archer_Run.png", 192, 192),
            "ATTACK": ("Archer_Shoot.png", 192, 192),
            "HURT": ("Archer_Idle.png", 192, 192),
        })
        # Load Effects
        am.load_effect("slash", "slash.png", 128, 128)
        am.load_effect("punch", "punch.png", 128, 128)
        am.load_effect("flame", "flamewallattack.png", 128, 128)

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
            sub = self.font.render(self.get_text("TITLE_SUB"), True, (200, 200, 200))
            self.screen.blit(sub, (320, 400))
        elif state == "EXPLORATION":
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
