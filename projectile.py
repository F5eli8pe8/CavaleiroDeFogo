import pygame
from settings import *

class Projectile(pygame.sprite.Sprite):
    def __init__(self, pos, direction, groups, obstacle_sprites):
        super().__init__(groups)

        self.image = pygame.image.load('assets/sprites/projectile.png').convert_alpha()

        if direction == -1:
            self.image = pygame.transform.flip(self.image, True, False)

        self.rect = self.image.get_rect(center=pos)
        self.speed = 10
        self.direction = direction

        self.obstacle_sprites = obstacle_sprites

    def check_collision(self):
        for sprite in self.obstacle_sprites:
            if sprite.rect.colliderect(self.rect):
                self.kill()
                return

    def check_bounds(self):
        map_width = len(LEVEL_MAP[0]) * TILE_SIZE
        map_height = len(LEVEL_MAP) * TILE_SIZE
        if (self.rect.right < -map_width or self.rect.left > map_width * 2 or
                self.rect.bottom < -map_height or self.rect.top > map_height * 2):
            self.kill()

    def update(self):
        self.rect.x += self.speed * self.direction
        self.check_collision()
        self.check_bounds()