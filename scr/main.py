import pygame
from jogo import Jogo
from config import *

pygame.init()

tela = pygame.display.set_mode((LARGURA, ALTURA))
clock = pygame.time.Clock()

jogo = Jogo()

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            exit()

    jogo.atualizar()
    jogo.desenhar(tela)

    clock.tick(FPS)