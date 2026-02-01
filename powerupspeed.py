import pygame
from powerup import PowerUp
from constants import *

class PowerUpSpeed(PowerUp):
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
            "yellow", # Colour
            (self.position.x + self.length * 0.3, self.position.y + self.length * 0.2), # Start pos
            (self.position.x + self.length * 0.8, self.position.y + self.length * 0.45), # End pos
            4 # Line width
        )
        pygame.draw.line(
            screen, # Surface
            "yellow", # Colour
            (self.position.x + self.length * 0.8, self.position.y + self.length * 0.45), # Start pos
            (self.position.x + self.length * 0.3, self.position.y + self.length * 0.8), # End pos
            4 # Line width
        )

    def update(self, dt):
        self.spawn_timer += dt
        if self.spawn_timer > POWER_UP_LIFESPAN_SECONDS:
            self.kill()
    
    def effect(self, player):
            player.speed_up_timer = POWER_UP_SPEED_LENGTH
            if not player.speed_up_active:
                player.speed_up_active = True
                player.speed *= POWER_UP_SPEED_MULTIPLIER