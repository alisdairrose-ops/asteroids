import os
import sys
import pygame
from constants import *
from logger import log_state, log_event
from player import Player
from  asteroid import Asteroid
from asteroidfield import AsteroidField
from score import Score
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    #initialize pygame
    pygame.init()
    
    # Set up display
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    background = pygame.image.load("star_background.jpg")
    background.convert()
    background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))
    scoreboard = pygame.freetype.SysFont("sans", 24)
    livesboard = pygame.freetype.SysFont("sans", 24)

    # Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    # Delta time clock
    clock = pygame.time.Clock()
    dt = 0

    # instantiate player
    player_instance = Player(
        SCREEN_CENTRE_X, # X position
        SCREEN_CENTRE_Y, # Y position
        PLAYER_RADIUS # Radius
        )
    lives = 3

    # instantiate asteroid field
    asteroid_field_instance = AsteroidField()

    # Score
    score = Score()

    # Main game loop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # set screen background
        screen.blit(background, (0, 0))

        # update
        for update in updatable:
            update.update(dt)

        for asteroid in asteroids:
            # Check player-asteroid collisions
            if player_instance.collides_with(asteroid):
                lives -= 1
                if lives <= 0:
                    log_event("player_hit")
                    print("Gamer Over!")
                    sys.exit()
                else:
                    log_event("player_hit")
                    # Reset player position
                    player_instance.position = pygame.Vector2(
                        SCREEN_CENTRE_X, SCREEN_CENTRE_Y
                    )
                    player_instance.velocity = pygame.Vector2(0, 0)

            # Check shot-asteroid collisions
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split(score)
                    shot.kill()
        
        # Draw score
        scoreboard.render_to(screen, (10, 10), f"Score: {score.points}", "white")
        # Draw lives
        livesboard.render_to(screen, (SCREEN_WIDTH - 100, 10), f"Lives: {lives}", "white")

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
