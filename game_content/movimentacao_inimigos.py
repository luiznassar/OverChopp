import pygame

from constant import VEL_INIMIGO, LARGURA_INIMIGO, ALTURA_INIMIGO
from constant import LARGURA_HITBOX_INIMIGO, ALTURA_HITBOX_INIMIGO
from game_content.mapa import MATRIZ_MAPA, TAMANHO_TILE, OFFSET_X, OFFSET_Y


# tamanho do passo da grade de navegacao
PASSO = 5

DIRECOES = [
    (0, -PASSO),
    (0, PASSO),
    (-PASSO, 0),
    (PASSO, 0)
]


# converte pixels para linha e coluna
def pixel_para_tile(x, y):

    coluna = (x - OFFSET_X) // TAMANHO_TILE
    linha = (y - OFFSET_Y) // TAMANHO_TILE

    return (linha, coluna)


# converte linha e coluna para pixels
def tile_para_pixel(linha, coluna):

    x = OFFSET_X + coluna * TAMANHO_TILE + TAMANHO_TILE // 2
    y = OFFSET_Y + linha * TAMANHO_TILE + TAMANHO_TILE // 2

    return (x, y)


# verifica se toda a hitbox cabe na posicao
def posicao_valida(x, y):

    rect = pygame.Rect(
        0, 0,
        LARGURA_HITBOX_INIMIGO,
        ALTURA_HITBOX_INIMIGO
    )

    rect.center = (x, y)

    linha_inicio = (rect.top - OFFSET_Y) // TAMANHO_TILE
    linha_fim = (rect.bottom - 1 - OFFSET_Y) // TAMANHO_TILE

    coluna_inicio = (rect.left - OFFSET_X) // TAMANHO_TILE
    coluna_fim = (rect.right - 1 - OFFSET_X) // TAMANHO_TILE

    for linha in range(linha_inicio, linha_fim + 1):

        for coluna in range(coluna_inicio, coluna_fim + 1):

            if not (0 <= linha < len(MATRIZ_MAPA)):
                return False

            if not (0 <= coluna < len(MATRIZ_MAPA[linha])):
                return False

            if MATRIZ_MAPA[linha][coluna] == 1:
                return False

    return True


# calcula previamente todas as posicoes livres
POSICOES_VALIDAS = {}

for y in range(
    OFFSET_Y,
    OFFSET_Y + len(MATRIZ_MAPA) * TAMANHO_TILE,
    PASSO
):

    for x in range(
        OFFSET_X,
        OFFSET_X + len(MATRIZ_MAPA[0]) * TAMANHO_TILE,
        PASSO
    ):

        if posicao_valida(x, y):

            POSICOES_VALIDAS[(x, y)] = True


# encontra a posicao livre mais proxima
def posicao_mais_proxima(x, y):

    return min(
        POSICOES_VALIDAS,
        key=lambda p: (p[0] - x)**2 + (p[1] - y)**2
    )


# algoritmo BFS otimizado
def buscar_caminho(inicio, destino, bloqueados):

    fila = [inicio]

    anteriores = {inicio: inicio}

    indice = 0

    melhor = inicio

    melhor_distancia = (
        (inicio[0] - destino[0])**2
        + (inicio[1] - destino[1])**2
    )

    while indice < len(fila):

        atual = fila[indice]

        indice += 1

        distancia = (
            (atual[0] - destino[0])**2
            + (atual[1] - destino[1])**2
        )

        if distancia < melhor_distancia:

            melhor = atual
            melhor_distancia = distancia

        if atual == destino:

            melhor = atual
            break

        for dx, dy in DIRECOES:

            nova_posicao = (
                atual[0] + dx,
                atual[1] + dy
            )

            if nova_posicao in POSICOES_VALIDAS:

                if nova_posicao not in anteriores:

                    if nova_posicao not in bloqueados:

                        anteriores[nova_posicao] = atual

                        fila.append(nova_posicao)

    # reconstrucao do caminho
    caminho = []

    atual = melhor

    while atual != inicio:

        caminho.append(atual)

        atual = anteriores[atual]

    caminho.reverse()

    return caminho


class Inimigo:

    def __init__(self, linha, coluna, caminho_imagem):

        self.vel = VEL_INIMIGO

        self.rect = pygame.Rect(
            0, 0,
            LARGURA_HITBOX_INIMIGO,
            ALTURA_HITBOX_INIMIGO
        )

        x, y = tile_para_pixel(linha, coluna)

        self.rect.center = posicao_mais_proxima(x, y)

        self.x = float(self.rect.centerx)
        self.y = float(self.rect.centery)

        self.destino = self.rect.center
        self.ultimo_tile = self.rect.center

        self.caminho = []

        self.ultimo_calculo = -250

        self.recuando = False

        # carrega as imagens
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
            self.baixo,
            (LARGURA_INIMIGO, ALTURA_INIMIGO)
        )

        self.cima = pygame.transform.scale(
            self.cima,
            (LARGURA_INIMIGO, ALTURA_INIMIGO)
        )

        self.esquerda = pygame.transform.scale(
            self.esquerda,
            (LARGURA_INIMIGO, ALTURA_INIMIGO)
        )

        self.direita = pygame.transform.flip(
            self.esquerda, True, False
        )

        self.imagem = self.baixo


    # desenha o inimigo
    def desenhar(self, SCREEN):

        rect_imagem = self.imagem.get_rect(
            #desenha na parte inferior da hitbox
            midbottom=self.rect.midbottom
        )

        SCREEN.blit(self.imagem, rect_imagem)


    # identifica as regioes ocupadas pelos outros inimigos
    def identificar_bloqueados(self, inimigos):

        bloqueados = {}

        for outro in inimigos:

            if outro != self:

                for posicao in (outro.rect.center, outro.destino):

                    x, y = posicao

                    for py in range(
                        y - ALTURA_HITBOX_INIMIGO,
                        y + ALTURA_HITBOX_INIMIGO + 1
                    ):

                        for px in range(
                            x - LARGURA_HITBOX_INIMIGO,
                            x + LARGURA_HITBOX_INIMIGO + 1
                        ):

                            if abs(px - x) < LARGURA_HITBOX_INIMIGO:

                                if abs(py - y) < ALTURA_HITBOX_INIMIGO:

                                    if (px, py) in POSICOES_VALIDAS:

                                        bloqueados[(px, py)] = True

        return bloqueados


    # movimenta o inimigo em direcao ao jogador
    def movimentacao(self, jogador, inimigos):

        agora = pygame.time.get_ticks()

        # verifica se chegou ao destino atual
        if (self.x, self.y) == self.destino:

            self.recuando = False

            # recalcula o caminho a cada 250 milissegundos
            if agora - self.ultimo_calculo >= 250:

                inicio = self.rect.center

                alvo = posicao_mais_proxima(
                    jogador.rect.centerx,
                    jogador.rect.centery
                )

                bloqueados = self.identificar_bloqueados(inimigos)

                self.caminho = buscar_caminho(
                    inicio,
                    alvo,
                    bloqueados
                )

                self.ultimo_calculo = agora

            if len(self.caminho) > 0:

                self.ultimo_tile = self.rect.center

                self.destino = self.caminho.pop(0)

        destino_x, destino_y = self.destino

        dx = destino_x - self.x
        dy = destino_y - self.y

        x_anterior = self.x
        y_anterior = self.y

        # direita
        if dx > 0:

            self.x += min(self.vel, dx)
            self.imagem = self.direita

        # esquerda
        elif dx < 0:

            self.x -= min(self.vel, abs(dx))
            self.imagem = self.esquerda

        # baixo
        elif dy > 0:

            self.y += min(self.vel, dy)
            self.imagem = self.baixo

        # cima
        elif dy < 0:

            self.y -= min(self.vel, abs(dy))
            self.imagem = self.cima

        self.rect.center = (
            round(self.x),
            round(self.y)
        )

        # verifica colisao com paredes
        colisao = not posicao_valida(
            self.rect.centerx,
            self.rect.centery
        )

        # verifica colisao com outros inimigos
        for outro in inimigos:

            if outro != self:

                if self.rect.colliderect(outro.rect):

                    colisao = True

        if colisao:

            self.x = x_anterior
            self.y = y_anterior

            self.rect.center = (
                round(self.x),
                round(self.y)
            )

            self.caminho = []

            if not self.recuando:

                self.destino = self.ultimo_tile

                self.recuando = True

            self.ultimo_calculo = -250