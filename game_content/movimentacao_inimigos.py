import pygame

from constant import VEL_INIMIGO, LARGURA_INIMIGO, ALTURA_INIMIGO
from game_content.mapa import MATRIZ_MAPA, TAMANHO_TILE, OFFSET_X, OFFSET_Y

# direcoes possiveis na matriz
DIRECOES = [
    (-1, 0),  # cima
    (1, 0),   # baixo
    (0, -1),  # esquerda
    (0, 1)    # direita
]


# converte coordenadas em pixels para linha e coluna
def pixel_para_tile(x, y):

    coluna = (x - OFFSET_X) // TAMANHO_TILE
    linha = (y - OFFSET_Y) // TAMANHO_TILE

    return (linha, coluna)


# converte linha e coluna para o centro do tile em pixels
def tile_para_pixel(linha, coluna):

    x = OFFSET_X + coluna * TAMANHO_TILE
    y = OFFSET_Y + linha * TAMANHO_TILE

    x += TAMANHO_TILE // 2
    y += TAMANHO_TILE // 2

    return (x, y)


# verifica se uma posicao da matriz esta livre
def posicao_valida(linha, coluna):

    if 0 <= linha < len(MATRIZ_MAPA):
        if 0 <= coluna < len(MATRIZ_MAPA[0]):
            if MATRIZ_MAPA[linha][coluna] == 0:
                return True

    return False


# algoritmo BFS para encontrar o menor caminho
def buscar_caminho(inicio, destino):

    # verifica se o destino e uma posicao valida
    if not posicao_valida(destino[0], destino[1]):
        return []

    # fila de posicoes que precisam ser analisadas
    fila = [(inicio, [])]

    # lista de posicoes que ja foram visitadas
    visitados = [inicio]

    while len(fila) > 0:

        atual, caminho = fila.pop(0)

        # verifica se encontrou o jogador
        if atual == destino:
            return caminho

        # analisa as quatro direcoes possiveis
        for dl, dc in DIRECOES:

            linha = atual[0] + dl
            coluna = atual[1] + dc

            nova_posicao = (linha, coluna)

            # verifica se a nova posicao pode ser acessada
            if posicao_valida(linha, coluna):

                if nova_posicao not in visitados:

                    visitados.append(nova_posicao)

                    fila.append(
                        (nova_posicao, caminho + [nova_posicao])
                    )

    return []


# classe responsavel pelos inimigos
class Inimigo:

    
    def __init__(self, x, y, caminho_imagem):

        # velocidade do inimigo
        self.vel = VEL_INIMIGO

        # caixa de colisao do inimigo
        self.rect = pygame.Rect(
            x, y, LARGURA_INIMIGO, ALTURA_INIMIGO
        )

        # carrega a imagem do inimigo
        self.imagem = pygame.image.load(caminho_imagem).convert_alpha()

        # redimensiona a imagem
        self.imagem = pygame.transform.scale(
            self.imagem, (LARGURA_INIMIGO, ALTURA_INIMIGO)
        )

    # desenha o inimigo na tela
    def desenhar(self, SCREEN):

        SCREEN.blit(self.imagem, self.rect)


    # movimenta o inimigo em direcao ao jogador
    def movimentacao(self, jogador):

        # verifica se o inimigo chegou ao centro do tile
        if self.rect.center == self.destino:

            # posicao atual do inimigo na matriz
            inicio = pixel_para_tile(
                self.rect.centerx,
                self.rect.centery
            )

            # posicao atual do jogador na matriz
            alvo = pixel_para_tile(
                jogador.rect.centerx,
                jogador.rect.centery
            )

            # calcula o menor caminho ate o jogador
            caminho = buscar_caminho(inicio, alvo)

            # define o proximo tile como destino
            if len(caminho) > 0:

                linha, coluna = caminho[0]

                self.destino = tile_para_pixel(
                    linha, coluna
                )

        # coordenadas do destino
        destino_x, destino_y = self.destino

        # distancia entre o inimigo e o destino
        dx = destino_x - self.rect.centerx
        dy = destino_y - self.rect.centery

        # movimentacao para a direita
        if dx > 0:
            self.rect.x += min(self.vel, dx)

        # movimentacao para a esquerda
        elif dx < 0:
            self.rect.x -= min(self.vel, abs(dx))

        # movimentacao para baixo
        elif dy > 0:
            self.rect.y += min(self.vel, dy)

        # movimentacao para cima
        elif dy < 0:
            self.rect.y -= min(self.vel, abs(dy))
