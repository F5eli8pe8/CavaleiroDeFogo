# enemy.py
import pygame
from settings import *

class Enemy(pygame.sprite.Sprite):
    def __init__(self, pos, groups, obstacle_sprites, patrol_distance=150):
        super().__init__(groups)


        self.original_image = pygame.image.load('assets/sprites/enemy.png').convert_alpha()
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect(midbottom=pos)

        self.obstacle_sprites = obstacle_sprites


        self.start_x = pos[0]
        self.patrol_distance = patrol_distance
        self.speed = 2
        self.direction = 1   
        self.health = 2

        self.invincible = False
        self.invincible_timer = 0
        self.INVINCIBLE_DURATION = 20  # frames
        self.hit_flash = 0

        self.vel_y = 0

    def apply_gravity(self):
        self.vel_y += GRAVITY
        self.rect.y += self.vel_y

        for sprite in self.obstacle_sprites:
            if sprite.rect.colliderect(self.rect):
                if self.vel_y > 0:
                    self.rect.bottom = sprite.rect.top
                    self.vel_y = 0

    def patrol(self):
        self.rect.x += self.speed * self.direction

        if self.rect.x >= self.start_x + self.patrol_distance:
            self.direction = -1
        elif self.rect.x <= self.start_x:
            self.direction = 1

        if self.direction == -1:
            self.image = pygame.transform.flip(self.original_image, True, False)
        else:
            self.image = self.original_image.copy()

        if self.hit_flash > 0:
            white = pygame.Surface(self.image.get_size(), pygame.SRCALPHA)
            white.fill((255, 255, 255, 160))
            self.image.blit(white, (0, 0))
            self.hit_flash -= 1

    def take_hit(self):
        if self.invincible:
            return
        self.health -= 1
        self.hit_flash = 8
        self.invincible = True
        self.invincible_timer = self.INVINCIBLE_DURATION

        if self.health <= 0:
            self.kill()

    def update(self):
        if self.invincible:
            self.invincible_timer -= 1
            if self.invincible_timer <= 0:
                self.invincible = False

        self.patrol()
        self.apply_gravity()