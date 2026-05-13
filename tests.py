import unittest
import pygame
import os

# Headless mode for testing
os.environ['SDL_VIDEODRIVER'] = 'dummy'
pygame.init()

from entities import Character, Enemy
from data_loader import DataLoader
from battle import BattleManager

class TestRPGSystems(unittest.TestCase):
    def setUp(self):
        # Mock screen for BattleManager which uses GameManager/font
        self.screen = pygame.display.set_mode((10, 10))
        from engine import GameManager
        self.gm = GameManager(self.screen)
        self.hero = Character(DataLoader.get_character("hero"))
        self.enemy = Enemy(DataLoader.get_enemy("enemy_gray"))

    def test_damage_calc(self):
        initial_hp = self.enemy.hp
        self.enemy.take_damage(20)
        self.assertEqual(self.enemy.hp, initial_hp - 20)
        self.assertEqual(self.enemy.anim_state, "HURT")

    def test_battle_init(self):
        bm = BattleManager(self.hero, [self.enemy], self.gm)
        # Hero speed 12, enemy 10. Hero should be first.
        self.assertEqual(bm.current_turn, self.hero)
        self.assertEqual(bm.state, "PLAYER_TURN")

    def test_turn_order(self):
        fast_enemy = Enemy(DataLoader.get_enemy("enemy_gray"))
        fast_enemy.speed = 100
        bm = BattleManager(self.hero, [fast_enemy], self.gm)
        self.assertEqual(bm.current_turn, fast_enemy)
        self.assertEqual(bm.state, "ENEMY_TURN")

if __name__ == "__main__":
    unittest.main()
