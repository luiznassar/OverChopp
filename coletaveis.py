import pygame
import random

#tamanho em que as imagens aparecem na tela
TAMANHO_IMAGEM = 45


class Coletavel:
    cor = (255, 255, 255)
    nome = "item"
    arquivo = None
    imagens = {}

    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 20, 20)
        #carrega a imagem so uma vez por tipo
        if self.arquivo not in Coletavel.imagens:
            img = pygame.image.load(self.arquivo).convert_alpha()
            Coletavel.imagens[self.arquivo] = pygame.transform.scale(img, (TAMANHO_IMAGEM, TAMANHO_IMAGEM))
        self.imagem = Coletavel.imagens[self.arquivo]

    def desenhar(self, tela):
        #centraliza a imagem na caixa de colisao
        area = self.imagem.get_rect(center=self.rect.center)
        tela.blit(self.imagem, area)

    def aplicar_efeito(self, jogador):
        pass


class Cerveja(Coletavel):
    nome = "cerveja"
    arquivo = "imagens/coletavel-cerveja.png"

    def aplicar_efeito(self, jogador):
        if jogador.bebado:
            jogador.fim_bebedeira = pygame.time.get_ticks() + 5000
        else:
            jogador.doses += 1
            if jogador.doses >= 3:
                jogador.embriagar()


class Energetico(Coletavel):
    nome = "energetico"
    arquivo = "imagens/coletavel-energetico.png"

    def aplicar_efeito(self, jogador):
        jogador.acelerar()


class Espetinho(Coletavel):
    nome = "espetinho"
    arquivo = "imagens/coletavel-espetinho.png"

    def aplicar_efeito(self, jogador):
        jogador.curar()


def criar_item(posicoes_livres=None, largura=800, altura=600):
    tipo = random.choice([Cerveja, Energetico, Espetinho])
    if posicoes_livres:
        x, y = random.choice(posicoes_livres)
    else:
        x = random.randint(0, largura - 20)
        y = random.randint(0, altura - 20)
    return tipo(x, y)


def coletar(jogador, item):
    jogador.coletados[item.nome] += 1
    item.aplicar_efeito(jogador)