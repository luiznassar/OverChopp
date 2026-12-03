import pygame
import sys
import os

#importando constantes necessárias
from constant import SCREEN, WIDTH, HEIGHT 

# localiza a pasta atual, e vai para a de imagens para carregar a imagem do mapa
PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))
CAMINHO_IMAGEM = os.path.join(PASTA_ATUAL, "..", "imagens", "mapa_bar.png")

# carrega a imagem e ajusta para o tamanho da tela
IMAGEM_MAPA = pygame.image.load(CAMINHO_IMAGEM)
IMAGEM_MAPA = pygame.transform.scale(IMAGEM_MAPA, (WIDTH, HEIGHT))

#definindo a grade
TAMANHO_TILE = 48
COLUNAS = 27
LINHAS = 16
OFFSET_X = (WIDTH - (COLUNAS * TAMANHO_TILE)) // 2
OFFSET_Y = 0

#matriz invisível para colisão
MATRIZ_MAPA = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1], 
    [1,1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,1], 
    [1,1,0,1,1,1,0,1,0,0,0,1,0,1,0,1,0,0,0,1,0,1,1,1,0,1,1], 
    [1,1,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,1,1], 
    [1,1,0,1,1,1,0,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,1,1,0,1,1], 
    [1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1], 
    [1,1,0,1,0,1,1,1,0,1,0,1,1,1,1,1,0,1,0,1,1,1,0,1,0,1,1], 
    [1,1,0,1,0,1,1,1,0,1,0,1,1,1,1,1,0,1,0,1,1,1,0,1,0,1,1], 
    [1,1,0,1,0,1,1,1,0,1,0,1,1,1,1,1,0,1,0,1,1,1,0,1,0,1,1],
    [1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1], 
    [1,1,0,1,1,1,0,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,1,1,0,1,1], 
    [1,1,0,1,1,1,0,1,1,1,0,0,0,1,0,0,0,1,1,1,0,1,1,1,0,1,1], 
    [1,1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1,1], 
    [1,1,0,1,1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,1,0,1,1,1,0,1,1], 
    [1,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,1], 
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1], 
]


# classe que gerencia o desenho e os limites do mapa
class Mapa:
    def __init__(self):
        self.imagem = IMAGEM_MAPA
        self.matriz = MATRIZ_MAPA
        self.limite = pygame.Rect(OFFSET_X, OFFSET_Y, COLUNAS * TAMANHO_TILE, LINHAS * TAMANHO_TILE)
        self.paredes = self._gerar_paredes()

    # cria um retângulo sólido para cada 1 da matriz
    def _gerar_paredes(self):
        paredes = []
        for linha_idx, linha in enumerate(self.matriz):
            for col_idx, valor in enumerate(linha):
                if valor == 1:
                    x = OFFSET_X + col_idx * TAMANHO_TILE
                    y = OFFSET_Y + linha_idx * TAMANHO_TILE
                    paredes.append(pygame.Rect(x, y, TAMANHO_TILE, TAMANHO_TILE))
        return paredes

    # move o personagem e impede que ele entre nos blocos 1 ou saia do mapa
    def limitar_movimento(self, rect_personagem, dx, dy):
        # testa primeiro o movimento horizontal
        rect_personagem.x += dx
        for parede in self.paredes:
            if rect_personagem.colliderect(parede):
                if dx > 0:
                    rect_personagem.right = parede.left
                elif dx < 0:
                    rect_personagem.left = parede.right

        # depois testa o movimento vertical
        rect_personagem.y += dy
        for parede in self.paredes:
            if rect_personagem.colliderect(parede):
                if dy > 0:
                    rect_personagem.bottom = parede.top
                elif dy < 0:
                    rect_personagem.top = parede.bottom

        # garante que nunca saia da área total do mapa
        rect_personagem.clamp_ip(self.limite)

    # desenha o mapa e, se debug for verdadeiro, mostra os blocos 1 em vermelho
    def desenhar(self, tela, debug=False):
        tela.blit(self.imagem, (0, 0))
        if debug:
            for parede in self.paredes:
                pygame.draw.rect(tela, (255, 0, 0), parede, 2)