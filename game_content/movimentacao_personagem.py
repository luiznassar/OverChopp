import pygame
from constant import VEL_PLAYER, WIDTH, HEIGHT, SCREEN

class player():
    #funcao que define o respectivo objeto "player"
    def __init__(self, x, y):
        #velocidade do player
        self.vel = VEL_PLAYER
        self.vel_normal = VEL_PLAYER
        #efeitos dos coletaveis
        self.bebado = False
        self.doses = 0
        self.fim_bebedeira = 0
        self.fim_turbo = 0
        self.coletados = {"cerveja": 0, "energetico": 0, "espetinho": 0}
        #caixa de colisao player
        self.rect = pygame.Rect(x, y, 23, 30)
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


    def embriagar(self):
        self.bebado = True
        self.doses = 0
        self.fim_bebedeira = pygame.time.get_ticks() + 5000

    def acelerar(self):
        self.vel = self.vel_normal + 2
        self.fim_turbo = pygame.time.get_ticks() + 5000

    def curar(self):
        self.bebado = False
        self.doses = 0
        self.fim_bebedeira = 0

    def atualizar_efeitos(self):
        agora = pygame.time.get_ticks()
        if agora > self.fim_bebedeira:
            self.bebado = False
        if agora > self.fim_turbo:
            self.vel = self.vel_normal




    

        
