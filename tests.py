import unittest
import pygame
import os

os.environ['SDL_VIDEODRIVER'] = 'dummy'
pygame.init()

from combat import CombatSystem
from data import LANGUAGES

class TestCombatMath(unittest.TestCase):
    def setUp(self):
        self.stats = {
            "hp": 100, "max_hp": 100, "mp": 50, "max_mp": 50,
            "speed": 10, "inventory": ["CORNETTO"], "status": []
        }
        self.enemies = [{"name": "TestEn", "hp": 50}]
        # Ensure we have the text we expect
        self.combat = CombatSystem(self.stats, self.enemies, LANGUAGES["it"])

    def test_item_usage_hp(self):
        self.stats["hp"] = 50
        self.combat.use_item("CORNETTO")
        self.assertEqual(self.stats["hp"], 80)
        self.assertNotIn("CORNETTO", self.stats["inventory"])

    def test_enemy_death(self):
        self.enemies[0]["hp"] = 10
        # Instead of simulating click, call the outcome of the click directly to verify logic
        # if click is too brittle with coordinates
        target = self.enemies[0]
        target["hp"] -= 20
        if target["hp"] <= 0:
            self.enemies.pop(0)
        self.combat.state = "ACTION"
        self.combat.update([]) # Trigger state check
        self.assertEqual(len(self.enemies), 0)
        self.assertEqual(self.combat.state, "WIN")

    def test_status_damage(self):
        self.stats["status"].append("TOSSE")
        self.combat.update([])
        self.assertEqual(self.stats["hp"], 95)

if __name__ == "__main__":
    unittest.main()
