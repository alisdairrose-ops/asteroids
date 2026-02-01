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
        pygame.draw.line(
            screen, # Surface
            "red", # Colour
            (self.position.x + self.length * 0.45, self.position.y + self.length * 0.2), # Start pos
            (self.position.x + self.length * 0.45, self.position.y + self.length * 0.8), # End pos
            4 # Line width
        )
        pygame.draw.line(
            screen, # Surface
            "red", # Colour
            (self.position.x + self.length * 0.2, self.position.y + self.length * 0.45), # Start pos
            (self.position.x + self.length * 0.8, self.position.y + self.length * 0.45), # End pos
            4 # Line width
        )

    def update(self, dt):
        self.spawn_timer += dt
        if self.spawn_timer > POWER_UP_LIFESPAN_SECONDS:
            self.kill()
    
    def effect(self, player):
            player.lives += 1