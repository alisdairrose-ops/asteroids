import pygame
from powerup import PowerUp
from constants import *

class PowerUpLives(PowerUp):
    def __init__(self, x, y, length):
        super().__init__(x, y, length)
        self.spawn_timer = 0.0
    
    def draw(self, screen):
        pygame.draw.rect(
            screen, # Surface
            "white", # Colour
            self.rectangle, # Rectangle
            LINE_WIDTH # Line width
            )

    def update(self, dt):
        self.spawn_timer += dt
        if self.spawn_timer > POWER_UP_LIFESPAN_SECONDS:
            self.kill()
    
    def effect(self, player):
            player.lives += 1