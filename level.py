import pygame
from settings import *
from player import Player
from tile import Tile
from enemy import Enemy
from camera import CameraGroup, InvisibleWall, Flag
from ui import UI


class Level:
    def __init__(self):
        self.display_surface = pygame.display.get_surface()

        
        self.ui = UI(self.display_surface)

        
        try:
            bg_raw = pygame.image.load('assets/sprites/BackFase.png').convert()
            bg_h = HEIGHT
            bg_w = int(bg_raw.get_width() * (bg_h / bg_raw.get_height()))
            self.bg_tile = pygame.transform.scale(bg_raw, (bg_w, bg_h))
        except FileNotFoundError:
            self.bg_tile = None

        self.parallax_speed = 0.3

        
        try:
            pygame.mixer.music.load('assets/sounds/music_fase.mp3')
            pygame.mixer.music.set_volume(0.4)
            pygame.mixer.music.play(-1)
        except FileNotFoundError:
            pass

        
        self.game_over   = False
        self.go_timer    = 0
        self.GO_DURATION = 180   

        
        self.won          = False
        self.win_timer    = 0
        self.WIN_DURATION = 240  

        self._setup_groups()
        self.create_map()

    def _setup_groups(self):
        self.visible_sprites    = CameraGroup()
        self.obstacle_sprites   = pygame.sprite.Group()
        self.projectile_sprites = pygame.sprite.Group()
        self.enemy_sprites      = pygame.sprite.Group()
        self.flag_sprites       = pygame.sprite.Group()

    def create_map(self):
        self.game_over = False
        self.go_timer  = 0
        self.won       = False
        self.win_timer = 0
        self._setup_groups()

        player_start = (TILE_SIZE, (len(LEVEL_MAP) - 2) * TILE_SIZE)

        for row_index, row in enumerate(LEVEL_MAP):
            for col_index, col in enumerate(row):
                x = col_index * TILE_SIZE
                y = row_index * TILE_SIZE

                if col == 'X':
                    Tile((x, y), [self.visible_sprites, self.obstacle_sprites])
                elif col == 'P':
                    player_start = (x, y)
                elif col == 'E':
                    Enemy(
                        pos=(x, y),
                        groups=[self.visible_sprites, self.enemy_sprites],
                        obstacle_sprites=self.obstacle_sprites,
                        patrol_distance=150
                    )
                elif col == 'F':
                    Flag(
                        pos=(x, y),
                        groups=[self.visible_sprites, self.flag_sprites]
                    )

        self.player = Player(
            player_start,
            [self.visible_sprites],
            self.obstacle_sprites
        )
        self.player.projectile_group = [self.visible_sprites, self.projectile_sprites]

        
        map_w = max(len(row) for row in LEVEL_MAP) * TILE_SIZE
        map_h = len(LEVEL_MAP) * TILE_SIZE
        wall_thickness = 32

        InvisibleWall(
            pygame.Rect(-wall_thickness, -HEIGHT, wall_thickness, map_h + HEIGHT * 2),
            self.obstacle_sprites
        )
        InvisibleWall(
            pygame.Rect(map_w, -HEIGHT, wall_thickness, map_h + HEIGHT * 2),
            self.obstacle_sprites
        )

        
        self.void_y = map_h + TILE_SIZE

    
    def draw_background(self, camera_offset_x):
        if self.bg_tile is None:
            self.display_surface.fill((0, 0, 0))
            return

        tile_w = self.bg_tile.get_width()
        scroll = int(camera_offset_x * self.parallax_speed) % tile_w
        x = -scroll
        while x < WIDTH:
            self.display_surface.blit(self.bg_tile, (x, 0))
            x += tile_w

    
    def check_projectile_enemy_collision(self):
        for projectile in list(self.projectile_sprites):
            hit_enemies = pygame.sprite.spritecollide(
                projectile, self.enemy_sprites, False)
            for enemy in hit_enemies:
                enemy.take_hit()
                projectile.kill()
                break

    def check_enemy_player_collision(self):
        if self.player.invincible or not self.player.alive:
            return
        if pygame.sprite.spritecollide(self.player, self.enemy_sprites, False):
            self.player.take_hit()

    def check_flag_collision(self):
        if pygame.sprite.spritecollide(self.player, self.flag_sprites, False):
            self.won = True
            pygame.mixer.music.stop()

    def check_void_death(self):
        if self.player.rect.top > self.void_y:
            self.player.alive = False

    
    def run(self):
        """Retorna 'menu' quando a fase termina com vitória, None caso contrário."""

        if self.won:
            self.draw_background(self.visible_sprites.offset.x)
            self.visible_sprites.custom_draw(self.player)
            self.ui.draw_hud(self.player.health)
            self.ui.draw_win_screen(self.win_timer, self.WIN_DURATION)
            self.win_timer += 1
            if self.win_timer >= self.WIN_DURATION:
                return 'menu'
            return None

        if self.game_over:
            self.draw_background(self.visible_sprites.offset.x)
            self.visible_sprites.custom_draw(self.player)
            self.ui.draw_hud(self.player.health)
            self.ui.draw_game_over(self.go_timer, self.GO_DURATION)
            self.go_timer += 1
            if self.go_timer >= self.GO_DURATION:
                self.create_map()
            return None

        self.visible_sprites.update()
        self.check_projectile_enemy_collision()
        self.check_enemy_player_collision()
        self.check_flag_collision()
        self.check_void_death()

        if not self.player.alive:
            self.game_over = True

        self.draw_background(self.visible_sprites.offset.x)
        self.visible_sprites.custom_draw(self.player)
        self.ui.draw_hud(self.player.health)
        return None