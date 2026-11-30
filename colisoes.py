import pygame
from constant import WIDTH, HEIGHT

def colisao_canto(cima,baixo,esquerda,direita,jogador):
    #verifica se o jogador colidiu com a borda da tela
    if jogador.rect.top < 0:
        cima = False
    if jogador.rect.bottom > HEIGHT:
        baixo = False
    if jogador.rect.left < 0:
        esquerda = False
    if jogador.rect.right > WIDTH:
        direita = False
    return cima,baixo,esquerda,direita