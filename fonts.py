
import pygame

_FONT_PATH = 'assets/fonts/PixelifySans-Regular.ttf'
_FALLBACK  = 'impact'

def _load(size):
    """Tenta carregar Pixelify Sans; usa fallback se o arquivo não existir."""
    try:
        return pygame.font.Font(_FONT_PATH, size)
    except FileNotFoundError:
        return pygame.font.SysFont(_FALLBACK, size)

def get_fonts():
    """Retorna um dicionário com todos os tamanhos de fonte usados no jogo."""
    return {
        'title'    : _load(80),   
        'option'   : _load(42),   
        'hud'      : _load(28),   
        'gameover' : _load(72),   
        'sub'      : _load(32),   
        'small'    : _load(22),  
        'symbols_hud'   : pygame.font.SysFont('segoeuisymbol', 28),
        'symbols_menu'  : pygame.font.SysFont('segoeuisymbol', 42),
    }