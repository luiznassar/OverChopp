import pygame
from game_content.movimentacao_personagem import player
from constant import SCREEN, WIDTH, HEIGHT, CLOCK, VEL_PLAYER, FPS
from rodar_jogo import rodar_jogo
from soundtrack.musica import musica_fundo
from colisoes import colisao_paredes


pygame.init()
pygame.mixer.init()

pygame.mixer.music.load(musica_fundo)
pygame.mixer.music.play(loops=-1)  # -1 repete em loop; 0 toca uma vez

rodar_jogo()