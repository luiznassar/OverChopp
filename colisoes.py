import pygame
from constant import WIDTH, HEIGHT
from game_content.mapa import MATRIZ_MAPA, TAMANHO_TILE, OFFSET_X, OFFSET_Y

def colisao_paredes(jogador):
    # Obtém as coordenadas do jogador
    x, y = jogador.rect.center

    # Calcula a posição do tile correspondente ao jogador
    tile_x = (x - OFFSET_X) // TAMANHO_TILE
    tile_y = (y - OFFSET_Y) // TAMANHO_TILE

    lista_colisoes = []

    #verifica se a colisao é por cima, por baixo, pela esquerda e/ou pela direita
    if jogador.rect.top < OFFSET_Y + tile_y * TAMANHO_TILE and MATRIZ_MAPA[tile_y - 1][tile_x] == 1 and "cima" not in lista_colisoes:
        lista_colisoes.append("cima")
    if jogador.rect.bottom > OFFSET_Y + tile_y * TAMANHO_TILE + TAMANHO_TILE and MATRIZ_MAPA[tile_y + 1][tile_x] == 1 and "baixo" not in lista_colisoes:
        lista_colisoes.append("baixo")
    if jogador.rect.left < OFFSET_X + tile_x * TAMANHO_TILE and MATRIZ_MAPA[tile_y][tile_x - 1] == 1 and "esquerda" not in lista_colisoes:
        lista_colisoes.append("esquerda")
    if jogador.rect.right > OFFSET_X + tile_x * TAMANHO_TILE + TAMANHO_TILE and MATRIZ_MAPA[tile_y][tile_x + 1] == 1 and "direita" not in lista_colisoes:
        lista_colisoes.append("direita")
    #colisoes diagonais
    if jogador.rect.top < OFFSET_Y + tile_y * TAMANHO_TILE and jogador.rect.left < OFFSET_X + tile_x * TAMANHO_TILE and MATRIZ_MAPA[tile_y - 1][tile_x - 1] == 1 and "cima" not in lista_colisoes and "esquerda" not in lista_colisoes:
        lista_colisoes.append("cima e esquerda")
    if jogador.rect.top < OFFSET_Y + tile_y * TAMANHO_TILE and jogador.rect.right > OFFSET_X + tile_x * TAMANHO_TILE + TAMANHO_TILE and MATRIZ_MAPA[tile_y - 1][tile_x + 1] == 1 and "cima" not in lista_colisoes and "direita" not in lista_colisoes:
        lista_colisoes.append("cima e direita")
    if jogador.rect.bottom > OFFSET_Y + tile_y * TAMANHO_TILE + TAMANHO_TILE and jogador.rect.left < OFFSET_X + tile_x * TAMANHO_TILE and MATRIZ_MAPA[tile_y + 1][tile_x - 1] == 1 and "baixo" not in lista_colisoes and "esquerda" not in lista_colisoes:
        lista_colisoes.append("baixo e esquerda")
    if jogador.rect.bottom > OFFSET_Y + tile_y * TAMANHO_TILE + TAMANHO_TILE and jogador.rect.right > OFFSET_X + tile_x * TAMANHO_TILE + TAMANHO_TILE and MATRIZ_MAPA[tile_y + 1][tile_x + 1] == 1 and "baixo" not in lista_colisoes and "direita" not in lista_colisoes:
        lista_colisoes.append("baixo e direita")
    return lista_colisoes


    