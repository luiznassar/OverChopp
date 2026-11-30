import pygame

#velocidade player
VEL_PLAYER = 5

#velocidade inimigos
VEL_INIMIGO = 3

#tamangho inimigos
TAMANHO_INIMIGO = 32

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