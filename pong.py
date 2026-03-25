import pygame
import sys
import random

pygame.init()
pygame.mixer.init()


LARGURA, ALTURA = 800, 600
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Pong Refatorado")
clock = pygame.time.Clock()


som_colisao = pygame.mixer.Sound("sons/colisao.mp3")
som_ponto = pygame.mixer.Sound("sons/ponto.mp3")
som_vitoria = pygame.mixer.Sound("sons/vitoria.mp3")

pygame.mixer.music.load("sons/musica.mp3")
pygame.mixer.music.set_volume(0.9)
pygame.mixer.music.play(-1)

som_vitoria.set_volume(1.0)


class Bola:
    def __init__(self, x, y, verdadeira=True):
        self.x = x
        self.y = y
        self.vel_x = random.choice([-5, 5])
        self.vel_y = random.choice([-5, 5])
        self.verdadeira = verdadeira
        self.cor = BRANCO if verdadeira else (
            random.randint(50, 255),
            random.randint(50, 255),
            random.randint(50, 255)
        )

    def mover(self):
        self.x += self.vel_x
        self.y += self.vel_y

    def desenhar(self):
        pygame.draw.circle(tela, self.cor, (int(self.x), int(self.y)), 7)

    def colisao_parede(self):
        if self.y <= 0 or self.y >= ALTURA:
            self.vel_y *= -1
            som_colisao.play()

    def colisao_raquete(self, raquete):
        rect_bola = pygame.Rect(self.x, self.y, 7, 7)
        if rect_bola.colliderect(raquete.rect):
            self.vel_x *= -1
            self.vel_y += random.randint(-2, 2)
            som_colisao.play()
            return True
        return False


class Raquete:
    def __init__(self, x):
        self.rect = pygame.Rect(x, ALTURA // 2 - 30, 10, 60)

    def mover(self, direcao):
        self.rect.y += direcao
        self.rect.y = max(0, min(ALTURA - 60, self.rect.y))

    def desenhar(self):
        pygame.draw.rect(tela, BRANCO, self.rect)


class Jogo:
    def __init__(self):
        self.bolas = [Bola(LARGURA // 2, ALTURA // 2, True)]
        self.player1 = Raquete(15)
        self.player2 = Raquete(LARGURA - 25)
        self.score1 = 0
        self.score2 = 0
        self.ultimo_spawn = pygame.time.get_ticks()
        self.estado = "menu"

    def menu(self):
        while self.estado == "menu":
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                    self.estado = "jogando"

            tela.fill(PRETO)

            fonte = pygame.font.SysFont(None, 50)
            texto = fonte.render("Pong", True, BRANCO)
            tela.blit(texto, texto.get_rect(center=(LARGURA//2, ALTURA//3)))

            aviso = pygame.font.SysFont(None, 30)
            txt = aviso.render("Pressione ESPAÇO para jogar", True, BRANCO)
            tela.blit(txt, txt.get_rect(center=(LARGURA//2, ALTURA//2)))

            pygame.display.flip()

    def atualizar(self):
        novas = []
        tempo = pygame.time.get_ticks()

        for bola in self.bolas[:]:
            bola.mover()
            bola.colisao_parede()

            if bola.colisao_raquete(self.player1) or bola.colisao_raquete(self.player2):
                if tempo - self.ultimo_spawn > 5000:
                    self.ultimo_spawn = tempo
                    for _ in range(3):
                        novas.append(Bola(bola.x, bola.y, False))

            if bola.x <= 0:
                if bola.verdadeira:
                    self.score2 += 1
                    som_ponto.play()
                self.bolas.remove(bola)

            elif bola.x >= LARGURA:
                if bola.verdadeira:
                    self.score1 += 1
                    som_ponto.play()
                self.bolas.remove(bola)

        self.bolas.extend(novas)

        if not self.bolas:
            self.bolas.append(Bola(LARGURA//2, ALTURA//2, True))

    def mover_ia(self):
        if self.player2.rect.centery < self.bolas[0].y:
            self.player2.mover(5)
        else:
            self.player2.mover(-5)

    def desenhar(self):
        tela.fill(PRETO)

        self.player1.desenhar()
        self.player2.desenhar()

        for b in self.bolas:
            b.desenhar()

        fonte = pygame.font.SysFont(None, 36)
        texto = fonte.render(f"{self.score1} - {self.score2}", True, BRANCO)
        tela.blit(texto, texto.get_rect(center=(LARGURA//2, 30)))

        pygame.display.flip()

    def tela_vitoria(self):
        pygame.mixer.music.stop()
        som_vitoria.play()

        vencedor = "Player 1" if self.score1 > self.score2 else "Player 2"

        while True:
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                    return

            tela.fill(PRETO)

            fonte = pygame.font.SysFont(None, 60)
            texto = fonte.render(f"{vencedor} venceu!", True, BRANCO)
            tela.blit(texto, texto.get_rect(center=(LARGURA//2, ALTURA//3)))

            placar = pygame.font.SysFont(None, 40).render(f"{self.score1} x {self.score2}", True, BRANCO)
            tela.blit(placar, placar.get_rect(center=(LARGURA//2, ALTURA//2)))

            pygame.display.flip()

    def rodar(self):
        while True:
            if self.estado == "menu":
                self.menu()

            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            keys = pygame.key.get_pressed()
            if keys[pygame.K_UP]:
                self.player1.mover(-5)
            if keys[pygame.K_DOWN]:
                self.player1.mover(5)

            self.mover_ia()
            self.atualizar()
            self.desenhar()

            if self.score1 >= 5 or self.score2 >= 5:
                self.tela_vitoria()
                break

            clock.tick(60)

jogo = Jogo()
jogo.rodar()

pygame.quit()
sys.exit()