import pygame
import sys
from engine import GameEngine

def main():
    pygame.init()
    screen = pygame.display.set_mode((960, 540))
    pygame.display.set_caption("School Run: La Campanella")
    clock = pygame.time.Clock()

    engine = GameEngine(screen)

    while engine.running:
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                engine.running = False

        engine.update(events)
        engine.draw()

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
