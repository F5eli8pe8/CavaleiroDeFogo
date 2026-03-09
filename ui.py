import pygame
from settings import *
from fonts import get_fonts


class UI:

    def __init__(self, surface):
        self.surface = surface

        f = get_fonts()
        self.font_hud_sym  = f['symbols_hud']  
        self.font_gameover = f['gameover']
        self.font_sub      = f['sub']


    def draw_hud(self, player_health):
        max_health = 3
        for i in range(max_health):
            symbol = '♥' if i < player_health else '♡'
            color  = (220, 50, 50) if i < player_health else (80, 80, 80)
            surf = self.font_hud_sym.render(symbol, True, color)
            self.surface.blit(surf, (16 + i * 36, 14))


    def draw_game_over(self, go_timer, go_duration):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        self.surface.blit(overlay, (0, 0))

        go_surf = self.font_gameover.render('GAME OVER', True, (220, 50, 50))
        self.surface.blit(go_surf, go_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40)))

        seconds_left = max(1, (go_duration - go_timer) // 60 + 1)
        sub_surf = self.font_sub.render(
            f'Reiniciando em {seconds_left}...', True, (220, 220, 220))
        self.surface.blit(sub_surf, sub_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 40)))


    def draw_win_screen(self, win_timer, win_duration):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        self.surface.blit(overlay, (0, 0))

        win_surf = self.font_gameover.render('PARABÉNS!', True, (255, 220, 60))
        self.surface.blit(win_surf, win_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50)))

        sub_surf = self.font_sub.render('Você completou a fase!', True, (255, 255, 255))
        self.surface.blit(sub_surf, sub_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20)))

        seconds_left = max(1, (win_duration - win_timer) // 60 + 1)
        hint_surf = self.font_sub.render(
            f'Voltando ao menu em {seconds_left}...', True, (200, 200, 200))
        self.surface.blit(hint_surf, hint_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 70)))