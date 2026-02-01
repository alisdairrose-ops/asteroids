
import pygame
from circleshape import CircleShape
from constants import *
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y, PLAYER_RADIUS, weapon):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0  # in degrees
        self.cooldown_timer = 0  # time until next shot can be fired
        self.speed_up_timer = 0  # time remaining for speed power-up
        self.shield_timer = 0  # time remaining for shield power-up
        self.weapon = weapon  # Placeholder for weapon type
        self.lives = PLAYER_START_LIVES
        self.speed = PLAYER_SPEED
        self.speed_up_active = False
        self.shield_active = False

    @property
    def weapon_name(self):
        return self.weapon.__name__

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)
        if self.shield_active:
            pygame.draw.circle(
                screen, # Surface
                "blue", # Colour
                (self.position.x, self.position.y), # Center
                self.radius + 5, # Radius
                LINE_WIDTH # Line width
                )

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
    
    def update(self, dt):
        keys = pygame.key.get_pressed()

        # Reduce cooldown timer
        self.cooldown_timer -= dt

        # Reduce speed-up timer
        if self.speed_up_active:
            self.speed_up_timer -= dt
        if self.speed_up_timer < 0:
            self.speed = PLAYER_SPEED
            self.speed_up_active = False

        # Reduce shield timer
        if self.shield_active:
            self.shield_timer -= dt
        if self.shield_timer < 0:
            self.shield_active = False

        # Rotate player based on key presses
        if keys[pygame.K_a]:    # Rotate left
            self.rotate(-dt)
        if keys[pygame.K_d]:    # Rotate right
            self.rotate(dt)
        if keys[pygame.K_w]:    # Move forward
            self.move(dt)
        if keys[pygame.K_s]:    # Move backward
            self.move(-dt)
        if keys[pygame.K_SPACE]:  # Shoot
            if self.cooldown_timer > 0:
                return None
            else:
                self.cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
                return self.shoot()
        

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * self.speed * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        return self.weapon(self.position.x, self.position.y, self.rotation)