import pygame
from shot import Shot
from circleshape import CircleShape
from constants import *

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.radius = PLAYER_RADIUS
        self.player_shot_cooldown_timer = 0.0
        
    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def update(self, dt):
        self.player_shot_cooldown_timer -= dt
        keys = pygame.key.get_pressed()
        if keys[pygame.K_d]:
            self.rotation += self.rotate(dt)
        if keys[pygame.K_a]:
            self.rotation -= self.rotate(dt)
        if keys[pygame.K_w]:
            self.position = self.move(dt)
        if keys[pygame.K_s]:
            self.position = self.move(-dt)  
        if keys[pygame.K_SPACE]:
            self.shoot() 

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector
        return self.position

  
    #player rotation
    def rotate(self, dt):
        return PLAYER_TURN_SPEED * dt
    
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)


    def shoot(self):
        if self.player_shot_cooldown_timer > 0:
            pass
        else:
            self.player_shot_cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
            Shot(self.position.x, self.position.y, self.rotation)