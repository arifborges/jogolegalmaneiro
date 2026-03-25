import pygame
import sys
from jogo import Jogo
from config import *

pygame.init()

tela = pygame.display.set_mode((LARGURA, ALTURA))
clock = pygame.time.Clock()

jogo = Jogo()

while True:
    if jogo.estado == "menu":
        jogo.menu(tela)

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if jogo.estado == "jogando":
        keys = pygame.key.get_pressed()

        if keys[pygame.K_UP]:
            jogo.player1.mover(-5)
        if keys[pygame.K_DOWN]:
            jogo.player1.mover(5)

        jogo.mover_ia()
        jogo.atualizar()
        jogo.desenhar(tela)

    elif jogo.estado == "fim":
        jogo.vitoria(tela)

    clock.tick(FPS)