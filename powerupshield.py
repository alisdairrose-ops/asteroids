import pygame
from powerup import PowerUp
from constants import *

class PowerUpShield(PowerUp):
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
        pygame.draw.circle(
            screen, # Surface
            "blue", # Colour
            (self.position.x + self.length * 0.5, self.position.y + self.length * 0.5), # Center
            self.length * 0.3, # Radius
        )

    def update(self, dt):
        self.spawn_timer += dt
        if self.spawn_timer > POWER_UP_LIFESPAN_SECONDS:
            self.kill()
    
    def effect(self, player):
            player.shield_timer = POWER_UP_SHIELD_LENGTH
            if not player.shield_active:
                player.shield_active = True