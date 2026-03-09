import pygame
import sys
from settings import *
from fonts import get_fonts

class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.clock = pygame.time.Clock()

        
        f = get_fonts()
        self.font_title   = f['title']
        self.font_option  = f['option']
        self.font_small   = f['small']
        self.font_symbols = f['symbols_menu']  

        
        self.options = ['Começar', 'Controles', 'Créditos', 'Sair']
        self.selected = 0  

    
        self.screen_stack = ['main'] 

       
        self.controls_lines = [
            'Mover       →  A / D  ou  ← / →',
            'Pular       →  W / ↑  ou  ESPAÇO',
            'Atirar      →  Z',
            '',
            'ESC  →  Voltar ao menu',
        ]
        self.credits_lines = [
            'Desenvolvido por:',
            'Valdenilson Felipe Souza Silva',
            'RU:4963097',
            '',
            'Disciplina: Linguagem de Programação Aplicada',
            'Instituição: Uninter',
            '',
            'Feito com  Pygame',
        ]


        self.COLOR_BG        = (15, 15, 25)
        self.COLOR_TITLE     = (255, 220, 60)
        self.COLOR_SELECTED  = (255, 220, 60)
        self.COLOR_NORMAL    = (200, 200, 210)
        self.COLOR_DIM       = (100, 100, 120)
        self.COLOR_LINE      = (50, 50, 70)

        try:
            bg_raw = pygame.image.load('assets/sprites/BackMenu.png').convert()
            self.bg = pygame.transform.scale(bg_raw, (WIDTH, HEIGHT))
        except FileNotFoundError:
            self.bg = None  

        self.bg_overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        self.bg_overlay.fill((0, 0, 0, 140))

        
        try:
            pygame.mixer.music.load('assets/sounds/music_menu.wav')
            pygame.mixer.music.set_volume(0.5)
            pygame.mixer.music.play(-1)  
        except FileNotFoundError:
            pass  

    def _draw_bg(self):
        if self.bg:
            self.screen.blit(self.bg, (0, 0))
        else:
            self.screen.fill(self.COLOR_BG)
        self.screen.blit(self.bg_overlay, (0, 0))

    
    def draw_main(self):
        self._draw_bg()

        pygame.draw.line(self.screen, self.COLOR_LINE,
                         (WIDTH // 6, HEIGHT // 2 - 10),
                         (WIDTH * 5 // 6, HEIGHT // 2 - 10), 1)

        title_surf = self.font_title.render('Cavaleiro de Fogo', True, self.COLOR_TITLE)
        title_rect = title_surf.get_rect(center=(WIDTH // 2, HEIGHT // 4))
        self.screen.blit(title_surf, title_rect)

        
        total_h = len(self.options) * 60
        start_y = HEIGHT // 2 + 20

        for i, option in enumerate(self.options):
            is_sel = (i == self.selected)
            color  = self.COLOR_SELECTED if is_sel else self.COLOR_NORMAL

            if is_sel:
                arrow_surf = self.font_symbols.render('›', True, self.COLOR_SELECTED)
                text_width = self.font_option.size(option)[0]
                arrow_x = WIDTH // 2 - text_width // 2 - arrow_surf.get_width() - 6
                arrow_rect = arrow_surf.get_rect(midleft=(arrow_x, start_y + i * 60))
                self.screen.blit(arrow_surf, arrow_rect)

            text_surf = self.font_option.render(option, True, color)
            text_rect = text_surf.get_rect(
                center=(WIDTH // 2, start_y + i * 60))
            self.screen.blit(text_surf, text_rect)

        
        hint = self.font_symbols.render('↑↓ navegar    ENTER selecionar', True, self.COLOR_DIM)
        self.screen.blit(hint, hint.get_rect(center=(WIDTH // 2, HEIGHT - 30)))

    
    def draw_subscreen(self, heading, lines):
        self._draw_bg()

        h_surf = self.font_option.render(heading, True, self.COLOR_TITLE)
        h_rect = h_surf.get_rect(center=(WIDTH // 2, 80))
        self.screen.blit(h_surf, h_rect)

        pygame.draw.line(self.screen, self.COLOR_LINE,
                         (WIDTH // 6, 110), (WIDTH * 5 // 6, 110), 1)

        SYMBOL_CHARS = ('↑', '↓', '←', '→', '›', '♥', '♡')
        for i, line in enumerate(lines):
            font = self.font_symbols if any(c in line for c in SYMBOL_CHARS) else self.font_small
            surf = font.render(line, True, self.COLOR_NORMAL)
            rect = surf.get_rect(center=(WIDTH // 2, 160 + i * 38))
            self.screen.blit(surf, rect)

        hint = self.font_symbols.render('ESC  →  Voltar', True, self.COLOR_DIM)
        self.screen.blit(hint, hint.get_rect(center=(WIDTH // 2, HEIGHT - 30)))

    
    def run(self):
        while True:
            current = self.screen_stack[-1]

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:

                    if current == 'main':
                        if event.key in (pygame.K_DOWN, pygame.K_s):
                            self.selected = (self.selected + 1) % len(self.options)
                        elif event.key in (pygame.K_UP, pygame.K_w):
                            self.selected = (self.selected - 1) % len(self.options)
                        elif event.key == pygame.K_RETURN:
                            choice = self.options[self.selected]
                            if choice == 'Começar':
                                pygame.mixer.music.stop()
                                return 'start'
                            elif choice == 'Controles':
                                self.screen_stack.append('controls')
                            elif choice == 'Créditos':
                                self.screen_stack.append('credits')
                            elif choice == 'Sair':
                                pygame.quit()
                                sys.exit()

                    else:
                        if event.key == pygame.K_ESCAPE:
                            self.screen_stack.pop()

            if current == 'main':
                self.draw_main()
            elif current == 'controls':
                self.draw_subscreen('CONTROLES', self.controls_lines)
            elif current == 'credits':
                self.draw_subscreen('CRÉDITOS', self.credits_lines)

            pygame.display.update()
            self.clock.tick(60)