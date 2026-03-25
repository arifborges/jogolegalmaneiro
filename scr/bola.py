import pygame
import random
from config import *

class Bola:
    def __init__(self, x, y, verdadeira=True):
        self.x = x
        self.y = y
        self.vel_x = random.choice([-VELOCIDADE_BOLA, VELOCIDADE_BOLA])
        self.vel_y = random.choice([-VELOCIDADE_BOLA, VELOCIDADE_BOLA])
        self.verdadeira = verdadeira
        self.cor = BRANCO if verdadeira else (
            random.randint(50,255),
            random.randint(50,255),
            random.randint(50,255)
        )

    def mover(self):
        self.x += self.vel_x
        self.y += self.vel_y

    def desenhar(self, tela):
        pygame.draw.circle(tela, self.cor, (int(self.x), int(self.y)), 7)
        