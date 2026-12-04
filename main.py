import pygame
from game_content.movimentacao_personagem import player
from constant import SCREEN, WIDTH, HEIGHT, CLOCK, VEL_PLAYER, FPS
from rodar_jogo import rodar_jogo
from soundtrack.musica import musica_fundo
from colisoes import colisao_paredes


pygame.init()
pygame.mixer.init()

rodar_jogo()