import os
import sys
import pygame
from constants import *
from logger import log_state, log_event
from player import Player
from  asteroid import Asteroid
from asteroidfield import AsteroidField
from poweruplives import PowerUpLives
from powerupshield import PowerUpShield
from powerupspawner import PowerUpSpawner
from powerupspeed import PowerUpSpeed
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
    
    # Player stats
    score = Score()

    # Fonts
    font = pygame.freetype.SysFont("sans", FONTSIZE)
    player_stats_text = ""

    # Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    powerups = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    PowerUpLives.containers = (powerups, updatable, drawable)
    PowerUpSpeed.containers = (powerups, updatable, drawable)
    PowerUpShield.containers = (powerups, updatable, drawable)
    PowerUpSpawner.containers = (updatable)

    # Delta time clock
    clock = pygame.time.Clock()
    dt = 0

    # instantiate player
    player_instance = Player(
        SCREEN_CENTRE_X, # X position
        SCREEN_CENTRE_Y, # Y position
        PLAYER_RADIUS, # Radius
        Shot # Shot weapon class
        )

    # instantiate asteroid field
    asteroid_field_instance = AsteroidField()
    power_up_instance = PowerUpSpawner()

    # Main game loop
    while True:
        log_state()
        rendered_fonts = []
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
                if player_instance.shield_active:
                    log_event("asteroid_shielded")
                    asteroid.split(score)
                    player_instance.shield_timer -= 1.0  # Reduce shield time on hit
                else:
                    player_instance.lives -= 1

                    if player_instance.lives <= 0:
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

            # Check powerup collisions
            for powerup in powerups:
                if powerup.collides_with_circle(player_instance):
                    powerup.effect(player_instance)
                    powerup.kill()

        
        player_stats_text = (f"Score: {score.points}\n"
                         f"Lives: {player_instance.lives}\n"
                         f"Weapon: {player_instance.weapon_name}")
        if player_instance.speed_up_active:
            player_stats_text += f"\nSpeed Boost: {player_instance.speed_up_timer:.1f}s"
        if player_instance.shield_active:
            player_stats_text += f"\nShield: {player_instance.shield_timer:.1f}s"
        
        # Render fonts
        for i, line in enumerate(player_stats_text.split("\n")):
            text_surface, text_rect = font.render(line, "white")
            text_rect.topleft = (MARGIN_X, MARGIN_Y + i * (FONTSIZE + SPACING_Y))
            rendered_fonts.append((text_surface, text_rect))

        # Draw player stats
        for text_surface, text_rect in rendered_fonts:
            screen.blit(text_surface, text_rect)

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
