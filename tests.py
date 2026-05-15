import unittest
import pygame
import os

# Headless mode for testing
os.environ['SDL_VIDEODRIVER'] = 'dummy'
pygame.init()

from classes import Character, Enemy
from utils import DataLoader, WIDTH, HEIGHT
from combat import CombatManager

class TestRPGSystems(unittest.TestCase):
    def setUp(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.char_data = DataLoader.get_class("warrior")
        self.enemy_data = DataLoader.get_enemy("slime")
        self.hero = Character(self.char_data)
        self.enemy = Enemy(self.enemy_data)

    def test_damage_calc(self):
        initial_hp = self.enemy.hp
        # Warrior atk is 20, Slime def is 5. Action multiplier 1.0 (basic). 20-5 = 15 dmg.
        self.enemy.take_damage(20)
        self.assertEqual(self.enemy.hp, initial_hp - 15)

    def test_defense_buff(self):
        initial_hp = self.hero.hp
        # Hero def 12. Defending doubles it to 24.
        self.hero.defending = True
        # Attack of 30. 30 - 24 = 6 dmg.
        self.hero.take_damage(30)
        self.assertEqual(self.hero.hp, initial_hp - 6)

    def test_movement(self):
        initial_pos = list(self.hero.pos)
        self.hero.move(1, 0) # Right
        self.assertEqual(self.hero.pos[0], initial_pos[0] + 5)

    def test_item_usage_no_crash(self):
        cm = CombatManager(self.hero, self.enemy)
        # Should not raise KeyError: 'cost'
        cm.execute_player_action("item_root")
        self.assertEqual(self.hero.hp, self.hero.max_hp) # Already at max, but should work

    def test_turn_logic(self):
        cm = CombatManager(self.hero, self.enemy)
        self.assertEqual(cm.state, "PLAYER_TURN")
        cm.execute_player_action("attack_basic")
        self.assertEqual(cm.state, "ANIMATION")
        self.assertEqual(cm.last_actor, "player")
        # Simulate timer end
        cm.message_timer = 1
        cm.update([])
        self.assertEqual(cm.state, "ENEMY_TURN")

if __name__ == "__main__":
    unittest.main()
