import pygame
import random
from soundtrack.musica import efeito_drink, efeito_comer
from constant import DURACAO_BEBEDEIRA

#tamanho em que as imagens aparecem na tela
TAMANHO_IMAGEM = 50

MAX_ESPETINHOS = 1


class Coletavel:
    cor = (255, 255, 255)
    nome = "item"
    titulo = "Item"
    arquivo = None
    peso = 1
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
    cor = (230, 200, 50)
    nome = "cerveja"
    titulo = "Cerveja"
    arquivo = "imagens/coletavel-cerveja.png"
    peso = 3

    def aplicar_efeito(self, jogador):
        #tocar efeito de beber cerveja
        pygame.mixer.Sound(efeito_drink).play()
        if jogador.bebado:
            #ja esta bebado: a cerveja renova o tempo da bebedeira
            jogador.fim_bebedeira = pygame.time.get_ticks() + DURACAO_BEBEDEIRA
        else:
            jogador.doses += 1
            if jogador.doses >= 3:
                jogador.embriagar()


class Energetico(Coletavel):
    cor = (50, 220, 50)
    nome = "energetico"
    titulo = "Energético"
    arquivo = "imagens/coletavel-energetico.png"
    peso = 3

    def aplicar_efeito(self, jogador):
        #tocar efeito de beber energetico
        pygame.mixer.Sound(efeito_drink).play()
        jogador.acelerar()


class Espetinho(Coletavel):
    cor = (230, 90, 50)
    nome = "espetinho"
    titulo = "Espetinho"
    arquivo = "imagens/coletavel-espetinho.png"
    peso = 2

    def aplicar_efeito(self, jogador):
        #tocar efeito de comer espetinho
        pygame.mixer.Sound(efeito_comer).play()
        #o espetinho so recupera uma vida (o sistema de vida fica guardado no jogador)
        jogador.vida.ganhar_vida()


#lista com os tipos de coletavel, usada no sorteio e no placar
TIPOS = [Cerveja, Energetico, Espetinho]


class TextoFlutuante:
    #texto que sobe e some, mostrado quando o jogador pega um item
    def __init__(self, texto, x, y, cor, fonte):
        self.imagem = fonte.render(texto, True, cor)
        self.sombra = fonte.render(texto, True, (0, 0, 0))
        self.x = x
        self.y = y
        self.tempo = 0
        self.duracao = 1.0

    def atualizar(self, dt):
        self.tempo += dt
        self.y -= 60 * dt

    def acabou(self):
        return self.tempo >= self.duracao

    def desenhar(self, tela):
        #fica mais transparente conforme o tempo passa
        alpha = int(255 * (1 - self.tempo / self.duracao))
        if alpha < 0:
            alpha = 0
        self.imagem.set_alpha(alpha)
        self.sombra.set_alpha(alpha)
        area = self.imagem.get_rect(center=(self.x, self.y))
        tela.blit(self.sombra, (area.x + 2, area.y + 2))
        tela.blit(self.imagem, area)


def carregar_icone(tipo, tamanho):
    #imagem do coletavel em tamanho pequeno, para o placar
    img = pygame.image.load(tipo.arquivo).convert_alpha()
    return pygame.transform.scale(img, (tamanho, tamanho))


def criar_item(posicoes_livres=None, largura=800, altura=600, itens_existentes=()):
    qtd_espetinhos = sum(1 for i in itens_existentes if isinstance(i, Espetinho))
    tipos_possiveis = list(TIPOS)
    if qtd_espetinhos >= MAX_ESPETINHOS:
        tipos_possiveis.remove(Espetinho)

    pesos = [t.peso for t in tipos_possiveis]
    tipo = random.choices(tipos_possiveis, weights=pesos, k=1)[0]

    if posicoes_livres:
        x, y = random.choice(posicoes_livres)
    else:
        x = random.randint(0, largura - 20)
        y = random.randint(0, altura - 20)
    return tipo(x, y)


def coletar(jogador, item):
    jogador.coletados[item.nome] += 1
    item.aplicar_efeito(jogador)