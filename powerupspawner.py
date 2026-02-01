import pygame
from powerup import PowerUp
from constants import *
import random
from poweruplives import PowerUpLives
from powerupshield import PowerUpShield
from powerupspeed import PowerUpSpeed

class PowerUpSpawner(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self, self.containers)
        self.spawn_timer = 0.0
        self.power_ups = [PowerUpLives, PowerUpSpeed, PowerUpShield]  # Add other power-up classes here

    def update(self, dt):
        self.spawn_timer += dt
        if self.spawn_timer > POWER_UP_SPAWN_RATE_SECONDS:
            self.spawn_timer = 0.0
            self.spawn_powerup()

    def spawn_powerup(self):
        x = random.uniform(POWER_UP_SIZE, SCREEN_WIDTH - POWER_UP_SIZE)
        y = random.uniform(POWER_UP_SIZE, SCREEN_HEIGHT - POWER_UP_SIZE)
        powerup_class = random.choice(self.power_ups)
        powerup_class(x, y, POWER_UP_SIZE)