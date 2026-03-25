import pygame

class Audio:
    def __init__(self):
        self.colisao = pygame.mixer.Sound("sons/colisao.mp3")
        self.ponto = pygame.mixer.Sound("sons/ponto.mp3")
        self.vitoria = pygame.mixer.Sound("sons/vitoria.mp3")

        pygame.mixer.music.load("sons/musica.mp3")
        pygame.mixer.music.set_volume(1.0)
        pygame.mixer.music.play(-1)

    def tocar_colisao(self):
        self.colisao.play()

    def tocar_ponto(self):
        self.ponto.play()

    def tocar_vitoria(self):
        pygame.mixer.music.stop()
        self.vitoria.play()