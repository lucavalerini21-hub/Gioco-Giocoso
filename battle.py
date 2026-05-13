import pygame
import random
from ui import BattleMenu
from data_loader import DataLoader
from assets import AssetManager

class EffectAnim:
    def __init__(self, name, pos, duration=30):
        self.frames = AssetManager().get_effect_frames(name)
        self.pos = pos
        self.timer = 0
        self.duration = duration
        self.active = True

    def update(self):
        self.timer += 1
        if self.timer >= self.duration:
            self.active = False

    def draw(self, screen):
        if not self.frames: return
        idx = (self.timer // (self.duration // len(self.frames))) % len(self.frames)
        sprite = self.frames[idx]
        rect = sprite.get_rect(center=self.pos)
        screen.blit(sprite, rect)

class BattleManager:
    def __init__(self, player, enemies, game_manager):
        self.player = player
        self.enemies = enemies
        self.game_manager = game_manager
        self.turn_queue = []
        self.current_turn = None
        self.state = "START"
        self.log = []
        self.menu = BattleMenu(["ATTACK_ROOT", "ITEM_ROOT"], DataLoader, game_manager)
        self.effects = []
        self.init_battle()

    def init_battle(self):
        participants = [self.player] + self.enemies
        self.turn_queue = sorted(participants, key=lambda x: x.speed, reverse=True)
        self.next_turn()

    def next_turn(self):
        if not self.enemies:
            self.state = "WIN"
            return
        if self.player.hp <= 0:
            self.state = "LOSE"
            return
        if not self.turn_queue:
            self.init_battle()
            return
        self.current_turn = self.turn_queue.pop(0)
        if self.current_turn != self.player and self.current_turn not in self.enemies:
            self.next_turn()
            return

        # Process status effects
        for effect in list(self.current_turn.status_effects):
            if effect.get("id") == "TOSSE":
                self.current_turn.hp -= effect["dot"]
                self.log.append(f"{self.game_manager.get_text(self.current_turn.name_key)} soffre per la Tosse! (-{effect['dot']} HP)")

        if self.current_turn.hp <= 0:
            if self.current_turn in self.enemies:
                self.enemies.remove(self.current_turn)
            self.next_turn()
            return

        if self.current_turn == self.player:
            self.state = "PLAYER_TURN"
        else:
            self.state = "ENEMY_TURN"

    def update(self, events):
        self.player.update_anim()
        for en in self.enemies:
            en.update_anim()
        for fx in list(self.effects):
            fx.update()
            if not fx.active: self.effects.remove(fx)

        if self.state == "PLAYER_TURN":
            for event in events:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    action_node = self.menu.handle_click(event.pos)
                    if action_node:
                        self.execute_action(self.player, action_node)
        elif self.state == "ENEMY_TURN":
            self.enemy_ai()
        if self.state == "ACTION":
            if self.player.anim_state == "IDLE" and all(en.anim_state == "IDLE" for en in self.enemies) and not self.effects:
                self.next_turn()

    def execute_action(self, actor, action_node):
        if action_node.is_terminal:
            dmg = actor.strength + action_node.action_data.get("damage", 0)
            if self.enemies:
                target = self.enemies[0]
                target.take_damage(dmg)
                actor.anim_state = "ATTACK"
                actor.anim_timer = 20
                self.effects.append(EffectAnim("slash", target.pos))
                self.log.append(f"{self.game_manager.get_text(actor.name_key)} usa {self.game_manager.get_text(action_node.name_key)}!")
                self.menu.reset()
                self.state = "ACTION"
        elif action_node.is_item_menu:
             # Basic implementation of first item
             self.player.hp = min(self.player.max_hp, self.player.hp + 30)
             self.log.append("Usato Cornetto! (+30 HP)")
             self.state = "ACTION"

    def enemy_ai(self):
        enemy = self.current_turn
        damage = enemy.strength
        self.player.take_damage(damage)
        enemy.anim_state = "ATTACK"
        enemy.anim_timer = 20
        self.effects.append(EffectAnim("punch", self.player.pos))
        self.log.append(f"{self.game_manager.get_text(enemy.name_key)} attacca!")
        self.state = "ACTION"

    def draw(self, screen):
        self.player.draw(screen, 250, 450)
        for i, en in enumerate(self.enemies):
            en.draw(screen, 750, 200 + i * 250)
        for fx in self.effects: fx.draw(screen)
        if self.state == "PLAYER_TURN": self.menu.draw(screen)
        font = self.game_manager.font
        for i, entry in enumerate(self.log[-3:]):
            text = font.render(entry, True, (255, 255, 255))
            screen.blit(text, (300, 650 + i * 40))
