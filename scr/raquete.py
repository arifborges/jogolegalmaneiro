import pygame
from config import *

class Raquete:
    def __init__(self, x):
        self.rect = pygame.Rect(x, ALTURA//2 - 30, RAQUETE_LARGURA, RAQUETE_ALTURA)

    def mover(self, direcao):
        self.rect.y += direcao
        self.rect.y = max(0, min(ALTURA - RAQUETE_ALTURA, self.rect.y))

    def desenhar(self, tela):
        pygame.draw.rect(tela, BRANCO, self.rect)