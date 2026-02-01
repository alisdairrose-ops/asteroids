import pygame

# Base class for game objects
class PolygonShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius, points):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius
        self.points = points

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass

    def collides_with(self, other_polygon):
        return self.position.distance_to(other_polygon.position) < (self.radius + other_polygon.radius)