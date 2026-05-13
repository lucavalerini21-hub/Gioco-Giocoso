import pygame
import sys
from engine import GameManager

def main():
    pygame.init()
    screen = pygame.display.set_mode((1024, 768))
    pygame.display.set_caption("Scuola di Cavalieri")
    clock = pygame.time.Clock()

    game = GameManager(screen)

    while game.is_running:
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                game.is_running = False

        game.update(events)
        game.draw()

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
