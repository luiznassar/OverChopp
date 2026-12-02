import pygame

#velocidade player
VEL_PLAYER = 4

#velocidade inimigos
VEL_INIMIGO = 3

#tamangho inimigos
LARGURA_INIMIGO = 32
ALTURA_INIMIGO = 46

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