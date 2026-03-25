import pygame
import random
from bola import Bola
from raquete import Raquete
from config import *
from audio import Audio

class Jogo:
    def __init__(self):
        self.audio = Audio()
        self.estado = "menu"
        self.player1 = Raquete(15)
        self.player2 = Raquete(LARGURA - 25)
        self.resetar()

    def resetar(self):
        self.bolas = [Bola(LARGURA//2, ALTURA//2, True)]
        self.score1 = 0
        self.score2 = 0
        self.tempo_spawn = pygame.time.get_ticks()

    def menu(self, tela):
        while self.estado == "menu":
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                    self.estado = "jogando"

            tela.fill(PRETO)

            fonte = pygame.font.SysFont(None, 60)
            tela.blit(fonte.render("Pong", True, BRANCO), (350, 150))

            aviso = pygame.font.SysFont(None, 30)
            tela.blit(aviso.render("Pressione ESPAÇO", True, BRANCO), (300, 300))

            pygame.display.flip()

    def atualizar(self):
        novas = []
        tempo = pygame.time.get_ticks()

        for bola in self.bolas[:]:
            bola.mover()

            if bola.y <= 0 or bola.y >= ALTURA:
                bola.vel_y *= -1
                self.audio.tocar_colisao()

            rect = pygame.Rect(bola.x, bola.y, 7, 7)

            if rect.colliderect(self.player1.rect) or rect.colliderect(self.player2.rect):
                bola.vel_x *= -1
                bola.vel_y += random.randint(-VARIACAO, VARIACAO)
                self.audio.tocar_colisao()

                if tempo - self.tempo_spawn > 5000:
                    self.tempo_spawn = tempo
                    for _ in range(3):
                        novas.append(Bola(bola.x, bola.y, False))

            if bola.x <= 0:
                if bola.verdadeira:
                    self.score2 += 1
                    self.audio.tocar_ponto()
                self.bolas.remove(bola)

            elif bola.x >= LARGURA:
                if bola.verdadeira:
                    self.score1 += 1
                    self.audio.tocar_ponto()
                self.bolas.remove(bola)

        self.bolas.extend(novas)

        if not self.bolas:
            self.bolas.append(Bola(LARGURA//2, ALTURA//2, True))

        if self.score1 >= PONTOS_MAX or self.score2 >= PONTOS_MAX:
            self.estado = "fim"

    def mover_ia(self):
        if self.player2.rect.centery < self.bolas[0].y:
            self.player2.mover(5)
        else:
            self.player2.mover(-5)

    def desenhar(self, tela):
        tela.fill(PRETO)

        self.player1.desenhar(tela)
        self.player2.desenhar(tela)

        for bola in self.bolas:
            bola.desenhar(tela)

        fonte = pygame.font.SysFont(None, 36)
        texto = fonte.render(f"{self.score1} - {self.score2}", True, BRANCO)
        tela.blit(texto, (350, 20))

        pygame.display.flip()

    def vitoria(self, tela):
        self.audio.tocar_vitoria()
        vencedor = "Player 1" if self.score1 > self.score2 else "Player 2"

        while self.estado == "fim":
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                    self.estado = "menu"
                    self.resetar()

            tela.fill(PRETO)

            fonte = pygame.font.SysFont(None, 60)
            tela.blit(fonte.render(f"{vencedor} venceu!", True, BRANCO), (250, 200))

            pygame.display.flip()