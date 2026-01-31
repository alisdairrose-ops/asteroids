import pygame
import constants
from logger import log_state
import player

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")

    #initialize pygame
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))

    # Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    player.Player.containers = (updatable, drawable)

    # Delta time clock
    clock = pygame.time.Clock()
    dt = 0

    # instantiate player
    player_instance = player.Player(
        constants.SCREEN_WIDTH // 2, # X position
        constants.SCREEN_HEIGHT // 2, # Y position
        constants.PLAYER_RADIUS # Radius
        )

    # Main game loop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # set screen background
        screen.fill("black")

        # update
        for update in updatable:
            update.update(dt)

        # draw
        for draw in drawable:
            draw.draw(screen)

        #refresh screen
        pygame.display.flip()

        # Limit frame rate and get delta time
        clock.tick(60)
        dt = clock.tick(60) / 1000  # Limit to 60 FPS and get delta time in seconds

if __name__ == "__main__":
    main()
