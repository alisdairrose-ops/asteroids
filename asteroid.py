import pygame
from polygonshape import PolygonShape
from constants import *
from logger import log_event
import random
from score import Score

class Asteroid(PolygonShape):
    def __init__(self, x, y, radius, points):
        super().__init__(x, y, radius, points)

    def draw(self, screen):
        pygame.draw.polygon(
            screen, # Surface
            "white", # Colour
            [(point.x + self.position.x, point.y + self.position.y) for point in self.points], # Points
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

            new_points1 = []
            new_points2 = []
            for point in self.points:
                new_points1.append(point * (new_radius / self.radius))
                new_points2.append(point * (new_radius / self.radius))
            asteroid1 = Asteroid(self.position.x, self.position.y, new_radius, new_points1)
            asteroid1.velocity = velocity1
            asteroid2 = Asteroid(self.position.x, self.position.y, new_radius, new_points2)
            asteroid2.velocity = velocity2