import pygame
from bola import Bola
from raquete import Raquete
from config import *
from audio import Audio

class Jogo:
    def __init__(self):
        self.audio = Audio()
        self.bolas = [Bola(LARGURA//2, ALTURA//2, True)]
        self.player1 = Raquete(15)
        self.player2 = Raquete(LARGURA - 25)
        self.score1 = 0
        self.score2 = 0
        self.ultimo_spawn = pygame.time.get_ticks()
        self.estado = "menu"

    def atualizar(self):
        for bola in self.bolas:
            bola.mover()

    def desenhar(self, tela):
        tela.fill(PRETO)

        self.player1.desenhar(tela)
        self.player2.desenhar(tela)

        for bola in self.bolas:
            bola.desenhar(tela)

        pygame.display.flip()