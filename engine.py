import pygame
import random
from data import LANGUAGES, STATUS_EFFECTS
from combat import CombatSystem

class GameEngine:
    def __init__(self, screen):
        self.screen = screen
        self.running = True
        self.state = "TITLE"
        self.language = "it"
        self.font = pygame.font.SysFont("comicsansms", 28)
        self.player_stats = {
            "hp": 100,
            "max_hp": 100,
            "mp": 50,
            "max_mp": 50,
            "speed": 10,
            "inventory": [],
            "status": [],
            "score": 0
        }
        self.combat_system = None
        self.start_time = pygame.time.get_ticks()
        self.grade = ""

    def get_text(self, key):
        return LANGUAGES[self.language].get(key, key)

    def calculate_grade(self):
        if self.player_stats["hp"] > 80: return "A"
        if self.player_stats["hp"] > 50: return "B"
        if self.player_stats["hp"] > 20: return "C"
        return "D"

    def update(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                if self.state == "TITLE":
                    if 400 < x < 560 and 200 < y < 250:
                        self.state = "PATH_SELECTION"
                    elif 400 < x < 560 and 260 < y < 310:
                        langs = list(LANGUAGES.keys())
                        idx = langs.index(self.language)
                        self.language = langs[(idx + 1) % len(langs)]
                elif self.state == "PATH_SELECTION":
                    if 300 < x < 450 and 200 < y < 250:
                        self.player_stats["status"].append("MAL_DI_TESTA")
                        self.state = "BUS"
                    elif 500 < x < 650 and 200 < y < 250:
                        self.player_stats["status"].append("BAGNATO")
                        self.state = "NICOLA"
                elif self.state == "NICOLA":
                    if 200 < x < 760:
                        if 200 < y < 240: # Option A
                            self.player_stats["inventory"].append("CORNETTO")
                            self._start_combat()
                        elif 250 < y < 290: # Option B
                            self.player_stats["inventory"].append("SIGARETTA")
                            self._start_combat()
                        elif 300 < y < 340: # Option C
                            self.player_stats["inventory"].append("CAFFE")
                            self._start_combat()
                elif self.state == "BUS":
                    self._start_combat()
                elif self.state == "PAGELLA":
                    if 400 < x < 560 and 400 < y < 450:
                        self.__init__(self.screen) # Reset

        if self.state == "BATTLE" and self.combat_system:
            self.combat_system.update(events)
            if self.combat_system.state == "WIN":
                self.grade = self.calculate_grade()
                self.state = "PAGELLA"
            elif self.combat_system.state == "LOSE":
                self.grade = "BOCCIATO"
                self.state = "PAGELLA"

    def _start_combat(self):
        enemies = [{"name": "Bullo", "hp": 50}, {"name": "Prof Storia", "hp": 80}]
        self.combat_system = CombatSystem(self.player_stats, enemies, LANGUAGES[self.language])
        self.state = "BATTLE"

    def draw(self):
        self.screen.fill((245, 245, 220))
        if self.state == "TITLE":
            title_surf = self.font.render(self.get_text("title"), True, (0, 0, 0))
            start_surf = self.font.render(self.get_text("start"), True, (0, 0, 255))
            lang_surf = self.font.render(f"Lang: {self.language.upper()}", True, (100, 100, 100))
            self.screen.blit(title_surf, (300, 100))
            self.screen.blit(start_surf, (400, 200))
            self.screen.blit(lang_surf, (400, 260))
        elif self.state == "PATH_SELECTION":
            prompt_surf = self.font.render(self.get_text("choose_path"), True, (0, 0, 0))
            bus_surf = self.font.render(self.get_text("bus"), True, (200, 0, 0))
            walk_surf = self.font.render(self.get_text("walk"), True, (0, 200, 0))
            self.screen.blit(prompt_surf, (300, 100))
            self.screen.blit(bus_surf, (300, 200))
            self.screen.blit(walk_surf, (500, 200))
        elif self.state == "BUS":
            msg = self.font.render(self.get_text("bus_stink"), True, (0, 100, 0))
            self.screen.blit(msg, (100, 200))
        elif self.state == "NICOLA":
            intro = self.font.render(self.get_text("nicola_intro"), True, (0, 0, 0))
            q1 = self.font.render(self.get_text("nicola_q1"), True, (0, 0, 0))
            a1 = self.font.render("A) " + self.get_text("ans_q1_a"), True, (0, 0, 255))
            b1 = self.font.render("B) " + self.get_text("ans_q1_b"), True, (0, 0, 255))
            c1 = self.font.render("C) " + self.get_text("ans_q1_c"), True, (0, 0, 255))
            self.screen.blit(intro, (100, 50))
            self.screen.blit(q1, (100, 100))
            self.screen.blit(a1, (200, 200))
            self.screen.blit(b1, (200, 250))
            self.screen.blit(c1, (200, 300))
        elif self.state == "BATTLE":
            if self.combat_system:
                self.combat_system.draw(self.screen)
        elif self.state == "PAGELLA":
            p_surf = self.font.render(self.get_text("pagella"), True, (0, 0, 0))
            g_surf = self.font.render(f"Voto: {self.grade}", True, (255, 0, 0))
            r_surf = self.font.render("Menu", True, (0, 0, 255))
            self.screen.blit(p_surf, (400, 100))
            self.screen.blit(g_surf, (400, 200))
            self.screen.blit(r_surf, (400, 400))
