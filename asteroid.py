import pygame
from circleshape import CircleShape
from constants import *
from logger import log_event
import random
from score import Score

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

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
    
    def split(self, score):
        # Remove exisisting asteroid
        self.kill()

        # Add score
        score.add_points(SCORE_PER_ASTEROID * (ASTEROID_MAX_RADIUS // self.radius))

        # Only split if above minimum size
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            # Create two smaller asteroids
            random_angle = random.uniform(20, 50)
            velocity1 = self.velocity.rotate(random_angle) * ASTEROID_SPLIT_SPEED_MULTIPLIER
            velocity2 = self.velocity.rotate(-random_angle) * ASTEROID_SPLIT_SPEED_MULTIPLIER
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid1.velocity = velocity1
            asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid2.velocity = velocity2