import pygame

# Base class for game objects
class PowerUp(pygame.sprite.Sprite):
    def __init__(self, x, y, length):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.length = length
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.rectangle = pygame.Rect(self.position.x, self.position.y, self.length, self.length)

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass

    def collides_with_circle(self, circle):
        circle_center = pygame.Vector2(circle.position.x, circle.position.y)
        rect_center = pygame.Vector2(self.rectangle.centerx, self.rectangle.centery)
        distance = circle_center.distance_to(rect_center)
        rect_half_diagonal = (((self.rectangle.width / 2) ** 2 + 
                               (self.rectangle.height / 2) ** 2) ** 0.5)
        return distance < (circle.radius + rect_half_diagonal)
    
    def effect(self, player):
        # must override
        pass