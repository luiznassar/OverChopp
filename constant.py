import pygame

#velocidade player
VEL_PLAYER = 4

#velocidade inimigos
VEL_INIMIGO = 2

#tamanho visual dos inimigos
LARGURA_INIMIGO = 32
ALTURA_INIMIGO = 46

# tamanho da hitbox dos inimigos
LARGURA_HITBOX_INIMIGO = 18
ALTURA_HITBOX_INIMIGO = 18

#largura tela
WIDTH = 1366

#altura tela
HEIGHT = 768

#tela
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))

#relogio
CLOCK = pygame.time.Clock()

#velocidade do jogo
FPS = 60

#quantidade de vida do jogador
VIDA_PLAYER = 3

#tempo que não pode morrer depois de tomar dano 
TEMPO_INVENCIVEL = 2000 

#duracao da bebedeira
DURACAO_BEBEDEIRA = 2500

