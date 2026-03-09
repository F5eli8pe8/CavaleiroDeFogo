import pygame
from settings import *
from projectile import Projectile

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, groups, obstacle_sprites):
        super().__init__(groups)

        self.idle_surf = pygame.image.load('assets/sprites/Idle.png').convert_alpha()
        self.jump_surf = pygame.image.load('assets/sprites/Jump.png').convert_alpha()
        self.shoot_surf = pygame.image.load('assets/sprites/Shoot.png').convert_alpha()

        self.walk_frames = [
            pygame.image.load('assets/sprites/walk1.png').convert_alpha(),
            pygame.image.load('assets/sprites/walk2.png').convert_alpha()
        ]

        self.frame_index = 0
        self.animation_speed = 0.1

        self.image = self.idle_surf
        self.rect = self.image.get_rect(midbottom=pos)
        self.direction = pygame.math.Vector2(0, 0)
        self.speed = 5
        self.jump_speed = -16
        self.gravity = GRAVITY
        self.obstacle_sprites = obstacle_sprites
        self.on_ground = False
        self.facing = 1
        self.shoot_cooldown = 0
        self.SHOOT_DELAY = 20
        self.is_shooting = False
        self.shoot_anim_timer = 0
        self.projectile_group = None

        try:
            self.shoot_sound = pygame.mixer.Sound('assets/sounds/fireball.mp3')
            self.shoot_sound.set_volume(0.6)
        except FileNotFoundError:
            self.shoot_sound = None

        self.health = 3
        self.alive = True
        self.invincible = False
        self.invincible_timer = 0
        self.INVINCIBLE_DURATION = 90  

        self.hit_flash_timer = 0

    def get_input(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.direction.x = 1
            self.facing = 1
        elif keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.direction.x = -1
            self.facing = -1
        else:
            self.direction.x = 0

        if (keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]) and self.on_ground:
            self.direction.y = self.jump_speed
            self.on_ground = False

        if keys[pygame.K_z] and self.shoot_cooldown <= 0 and self.projectile_group is not None:
            self.shoot()

    def shoot(self):
        """Cria um projétil na ponta da mão do player."""
        if self.facing == 1:
            spawn_pos = self.rect.midright
        else:
            spawn_pos = self.rect.midleft

        Projectile(
            pos=spawn_pos,
            direction=self.facing,
            groups=self.projectile_group,
            obstacle_sprites=self.obstacle_sprites
        )

        self.shoot_cooldown = self.SHOOT_DELAY
        self.is_shooting = True
        self.shoot_anim_timer = 8

        if self.shoot_sound:
            self.shoot_sound.play()

    def take_hit(self):
        """Chamado pelo Level quando um inimigo toca o player."""
        if self.invincible or not self.alive:
            return
        self.health -= 1
        self.hit_flash_timer = self.INVINCIBLE_DURATION
        self.invincible = True
        self.invincible_timer = self.INVINCIBLE_DURATION
        if self.health <= 0:
            self.alive = False

    def apply_gravity(self):
        self.direction.y += self.gravity
        self.rect.y += self.direction.y

    def collision(self, direction):
        """Detecta e resolve colisão com tiles em um eixo por vez."""
        if direction == 'horizontal':
            MARGIN = 4
            slim_rect = self.rect.inflate(0, -MARGIN * 2) 

            for sprite in self.obstacle_sprites:
                if sprite.rect.colliderect(slim_rect):
                    if self.direction.x > 0:  
                        self.rect.right = sprite.rect.left
                    elif self.direction.x < 0:  
                        self.rect.left = sprite.rect.right

        if direction == 'vertical':
            self.on_ground = False
            for sprite in self.obstacle_sprites:
                if sprite.rect.colliderect(self.rect):
                    if self.direction.y > 0:  
                        self.rect.bottom = sprite.rect.top
                        self.on_ground = True
                    elif self.direction.y < 0:  
                        self.rect.top = sprite.rect.bottom
                    self.direction.y = 0

    def animate(self):
        pos_base = self.rect.midbottom

        
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1
        if self.shoot_anim_timer > 0:
            self.shoot_anim_timer -= 1
        else:
            self.is_shooting = False

        
        if self.invincible:
            self.invincible_timer -= 1
            if self.invincible_timer <= 0:
                self.invincible = False

        
        if not self.on_ground:
            self.image = self.jump_surf
        elif self.is_shooting:
            self.image = self.shoot_surf
        elif self.direction.x != 0:
            self.frame_index += self.animation_speed
            if self.frame_index >= len(self.walk_frames):
                self.frame_index = 0
            self.image = self.walk_frames[int(self.frame_index)]
        else:
            self.image = self.idle_surf
            self.frame_index = 0

        
        if self.facing == -1:
            self.image = pygame.transform.flip(self.image, True, False)

        
        if self.invincible and (self.invincible_timer // 6) % 2 == 0:
            self.image = self.image.copy()
            self.image.set_alpha(80)
        else:
            self.image.set_alpha(255)

        
        self.rect = self.image.get_rect(midbottom=pos_base)

    def update(self):
        self.get_input()

        
        self.rect.x += self.direction.x * self.speed
        self.collision('horizontal')

        
        self.apply_gravity()
        self.collision('vertical')

        self.animate()