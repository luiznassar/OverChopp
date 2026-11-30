import pygame
from constant import VEL_PLAYER, WIDTH, HEIGHT, SCREEN

class player():
    #funcao que define o respectivo objeto "player"
    def __init__(self, x, y):
        #velocidade do player
        self.vel = VEL_PLAYER
        #caixa de colisao player
        self.rect = pygame.Rect(x, y, 23, 20)
        #imagens do player
        self.direita = pygame.image.load("imagens/personagem_direita.png").convert_alpha()
        #redimensiona a imagem do player para o tamanho da caixa de colisao
        self.direita = pygame.transform.scale(self.direita, (42, 54))
        self.esquerda = pygame.image.load("imagens/personagem_esquerda.png").convert_alpha()
        self.esquerda = pygame.transform.scale(self.esquerda, (42, 54))
        self.cima = pygame.image.load("imagens/personagem_cima.png").convert_alpha()
        self.cima = pygame.transform.scale(self.cima, (42, 54))
        self.baixo = pygame.image.load("imagens/personagem.png").convert_alpha()
        self.baixo = pygame.transform.scale(self.baixo, (42, 54))
        self.imagem = self.baixo  # imagem inicial do player

    #desenhar sprite do player na tela
    def desenhar(self, SCREEN):
        #centra a imagem do player na caixa de colisao
        area = self.imagem.get_rect(center=self.rect.center)
        #cola a caixa de colisao na parte de baixo do player
        area.bottom = self.rect.bottom
        SCREEN.blit(self.imagem, area)
    
    def movimentacao(self, dx, dy):
        #o player esta sempre em movimento, so muda a direcao do movimento de acordo com a tecla pressionada
        self.rect.x += dx * self.vel
        self.rect.y += dy * self.vel
        #atualiza a imagem do player de acordo com a direcao do movimento
        if dx > 0:
            self.imagem = self.direita
        elif dx < 0:
            self.imagem = self.esquerda
        elif dy > 0:
            self.imagem = self.baixo
        elif dy < 0:
            self.imagem = self.cima

    

        
