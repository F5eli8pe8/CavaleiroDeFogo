import pygame, sys
from settings import *
from level import Level
from menu import Menu

class Game:
    def __init__(self):
        pygame.mixer.pre_init(44100, -16, 2, 512)  
        pygame.init()
        pygame.mixer.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption('Cavaleiro de Fogo')
        self.clock = pygame.time.Clock()

    def run(self):
        while True:
            menu = Menu(self.screen)
            menu.run()

            
            level = Level()
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()

                self.screen.fill('black')  
                result = level.run()
                pygame.display.update()
                self.clock.tick(60)

                
                if result == 'menu':
                    break

if __name__ == '__main__':
    game = Game()
    game.run()