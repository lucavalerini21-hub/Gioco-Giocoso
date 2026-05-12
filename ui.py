import pygame

class MenuBox:
    def __init__(self, rect, text, children=None):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.children = children or []
        self.expanded = False
        self.font = pygame.font.SysFont("comicsansms", 20)

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 255, 255), self.rect)
        pygame.draw.rect(screen, (0, 0, 0), self.rect, 2)
        text_surf = self.font.render(self.text, True, (0, 0, 0))
        screen.blit(text_surf, (self.rect.x + 5, self.rect.y + 5))

        if self.expanded:
            for child in self.children:
                child.draw(screen)

    def collapse_all(self):
        self.expanded = False
        for child in self.children:
            child.collapse_all()

    def handle_click(self, pos, siblings=None):
        if self.rect.collidepoint(pos):
            if not self.children:
                return True, self.text

            # If we're expanding this one, collapse siblings first (UI requirement)
            if not self.expanded and siblings:
                for sibling in siblings:
                    if sibling != self:
                        sibling.collapse_all()

            self.expanded = not self.expanded
            return True, None

        if self.expanded:
            for child in self.children:
                clicked, action = child.handle_click(pos, self.children)
                if clicked:
                    return True, action
        return False, None
