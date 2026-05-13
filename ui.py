import pygame

class MenuNode:
    def __init__(self, action_data, data_loader):
        self.id = action_data["id"]
        self.name_key = action_data["name"]
        self.children = []
        self.is_terminal = "children" not in action_data and not action_data.get("is_item_menu", False)
        self.is_item_menu = action_data.get("is_item_menu", False)
        self.action_data = action_data

        if "children" in action_data:
            for child_id in action_data["children"]:
                child_data = data_loader.get_action(child_id)
                if child_data:
                    self.children.append(MenuNode(child_data, data_loader))

class BattleMenu:
    def __init__(self, root_action_ids, data_loader, game_manager):
        self.nodes = []
        for aid in root_action_ids:
            data = data_loader.get_action(aid)
            if data:
                self.nodes.append(MenuNode(data, data_loader))
        self.game_manager = game_manager
        self.stack = [self.nodes]
        self.font = game_manager.font
        self.rects = []

    def draw(self, screen):
        self.rects = []
        for i, level in enumerate(self.stack):
            x = 50 + i * 160
            for j, node in enumerate(level):
                y = 300 + j * 50
                rect = pygame.Rect(x, y, 150, 45)
                self.rects.append((rect, i, j))

                pygame.draw.rect(screen, (255, 255, 255), rect)
                pygame.draw.rect(screen, (0, 0, 0), rect, 2)
                text = self.font.render(self.game_manager.get_text(node.name_key), True, (0, 0, 0))
                screen.blit(text, (x + 5, y + 5))

    def handle_click(self, pos):
        for rect, level_idx, node_idx in reversed(self.rects):
            if rect.collidepoint(pos):
                # If we click on a previous level, collapse others
                while len(self.stack) > level_idx + 1:
                    self.stack.pop()

                node = self.stack[level_idx][node_idx]
                if node.is_terminal:
                    return node
                elif node.is_item_menu:
                    # Special handling for item menu if implemented
                    return node
                else:
                    if len(self.stack) == level_idx + 1:
                        self.stack.append(node.children)
                return None
        return None

    def reset(self):
        while len(self.stack) > 1:
            self.stack.pop()
