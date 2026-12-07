import pygame

from constant import SCREEN, VEL_INIMIGO, LARGURA_INIMIGO, ALTURA_INIMIGO
from game_content.mapa import MATRIZ_MAPA, TAMANHO_TILE, OFFSET_X, OFFSET_Y
from constant import LARGURA_HITBOX_INIMIGO, ALTURA_HITBOX_INIMIGO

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
def buscar_caminho(inicio, destino, bloqueados):

    if not posicao_valida(destino[0], destino[1]):
        return []

    fila = [(inicio, [])]

    visitados = [inicio]

    while len(fila) > 0:

        atual, caminho = fila.pop(0)

        if atual == destino:
            return caminho

        for dl, dc in DIRECOES:

            linha = atual[0] + dl
            coluna = atual[1] + dc

            nova_posicao = (linha, coluna)

            if posicao_valida(linha, coluna):

                if nova_posicao not in visitados:

                    if nova_posicao not in bloqueados:

                        visitados.append(nova_posicao)

                        fila.append(
                            (nova_posicao, caminho + [nova_posicao])
                        )

    return []


# classe responsavel pelos inimigos
class Inimigo:

    
    def __init__(self, linha, coluna, caminho_imagem):

        self.vel = VEL_INIMIGO

        self.rect = pygame.Rect(
            0, 0, LARGURA_HITBOX_INIMIGO, ALTURA_HITBOX_INIMIGO
        )

        self.rect.center = tile_para_pixel(linha, coluna)

        self.destino = self.rect.center

        self.ultimo_tile = self.rect.center

        # carrega as imagens de cada direcao
        self.baixo = pygame.image.load(
            caminho_imagem + "_baixo.png"
        ).convert_alpha()

        self.cima = pygame.image.load(
            caminho_imagem + "_cima.png"
        ).convert_alpha()

        self.esquerda = pygame.image.load(
            caminho_imagem + "_esquerda.png"
        ).convert_alpha()

        # redimensiona as imagens
        self.baixo = pygame.transform.scale(
            self.baixo, (LARGURA_INIMIGO, ALTURA_INIMIGO)
        )

        self.cima = pygame.transform.scale(
            self.cima, (LARGURA_INIMIGO, ALTURA_INIMIGO)
        )

        self.esquerda = pygame.transform.scale(
            self.esquerda, (LARGURA_INIMIGO, ALTURA_INIMIGO)
        )

        self.direita = pygame.transform.flip(
            self.esquerda, True, False
        )

        # imagem inicial do inimigo
        self.imagem = self.baixo

    # desenha o inimigo na tela
    def desenhar(self, SCREEN):

        rect_imagem = self.imagem.get_rect(
            center=self.rect.center
        )

        SCREEN.blit(self.imagem, rect_imagem)

    #impede que inimigos parem um na frente do outro
    def identificar_bloqueados(self, inimigos):

        bloqueados = []

        for outro_inimigo in inimigos:

            if outro_inimigo != self:

                posicao = pixel_para_tile(
                    outro_inimigo.rect.centerx,
                    outro_inimigo.rect.centery
                )

                destino = pixel_para_tile(
                    outro_inimigo.destino[0],
                    outro_inimigo.destino[1]
                )

                bloqueados.append(posicao)
                bloqueados.append(destino)

        return bloqueados

    # movimenta o inimigo em direcao ao jogador
    def movimentacao(self, jogador, inimigos):

        # verifica se chegou ao centro do tile
        if self.rect.center == self.destino:

            self.ultimo_tile = self.rect.center

            inicio = pixel_para_tile(
                self.rect.centerx,
                self.rect.centery
            )

            alvo = pixel_para_tile(
                jogador.rect.centerx,
                jogador.rect.centery
            )

            # identifica os outros inimigos
            bloqueados = self.identificar_bloqueados(inimigos)

            # calcula o caminho evitando os outros inimigos
            caminho = buscar_caminho(inicio, alvo, bloqueados)

            if len(caminho) > 0:

                linha, coluna = caminho[0]

                self.destino = tile_para_pixel(
                    linha, coluna
                )

        # coordenadas do destino
        destino_x, destino_y = self.destino

        dx = destino_x - self.rect.centerx
        dy = destino_y - self.rect.centery

        # salva a posicao anterior
        posicao_anterior = self.rect.copy()

        # direita
        if dx > 0:
            self.rect.x += min(self.vel, dx)
            self.imagem = self.direita

        # esquerda
        elif dx < 0:
            self.rect.x -= min(self.vel, abs(dx))
            self.imagem = self.esquerda

        # baixo
        elif dy > 0:
            self.rect.y += min(self.vel, dy)
            self.imagem = self.baixo

        # cima
        elif dy < 0:
            self.rect.y -= min(self.vel, abs(dy))
            self.imagem = self.cima

        # verifica colisao com outros inimigos
        for outro_inimigo in inimigos:

            if outro_inimigo != self:

                if self.rect.colliderect(outro_inimigo.rect):

                    # cancela o movimento
                    self.rect = posicao_anterior.copy()

                    # retorna ao ultimo centro de tile
                    self.destino = self.ultimo_tile
