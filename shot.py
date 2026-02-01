import pygame
from circleshape import CircleShape
from constants import *

class Shot(CircleShape):
    def __init__(self, x, y, rotation):
        super().__init__(x, y, SHOT_RADIUS)
        direction = pygame.Vector2(0, 1).rotate(rotation)
        self.velocity = direction * PLAYER_SHOOT_SPEED
        self.name = "Shot"

    def __name__(self):
        return self.name
    
    def draw(self, screen):
        pygame.draw.circle(
            screen, # Surface
            "white", # Colour
            (self.position.x, self.position.y), # Center
            self.radius, # Radius
            LINE_WIDTH # Line width
            )

    def update(self, dt):
        self.position += self.velocity * dt