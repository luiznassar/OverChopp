import pygame
import random


class Coletavel:
    cor = (255, 255, 255)
    nome = "item"

    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 20, 20)

    def desenhar(self, tela):
        pygame.draw.rect(tela, self.cor, self.rect)

    def aplicar_efeito(self, jogador):
        pass


class Cerveja(Coletavel):
    cor = (230, 200, 50)
    nome = "cerveja"

    def aplicar_efeito(self, jogador):
        if jogador.bebado:
            jogador.fim_bebedeira = pygame.time.get_ticks() + 5000
        else:
            jogador.doses += 1
            if jogador.doses >= 3:
                jogador.embriagar()


class Energetico(Coletavel):
    cor = (50, 220, 50)
    nome = "energetico"

    def aplicar_efeito(self, jogador):
        jogador.acelerar()


class Espetinho(Coletavel):
    cor = (200, 80, 40)
    nome = "espetinho"

    def aplicar_efeito(self, jogador):
        jogador.bebado = False
        jogador.doses = 0
        jogador.fim_bebedeira = 0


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
