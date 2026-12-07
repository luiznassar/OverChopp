import pygame
from constant import VIDA_PLAYER, TEMPO_INVENCIVEL, WIDTH
from random import randint
from soundtrack.musica import grunhido1, grunhido2, grunhido3, grunhido4

#tamanho e posicao do painel dos coracoes
#ele fica a esquerda do cronometro do placar, que comeca em WIDTH - 160
LARGURA_PAINEL_VIDA = 130
ALTURA_PAINEL_VIDA = 48
X_PAINEL_VIDA = WIDTH - 160 - 10 - LARGURA_PAINEL_VIDA
Y_PAINEL_VIDA = 6


class SistemaVida:
    def __init__(self):
        #quantidade de vidas que o jogador tem agora
        self.vida = VIDA_PLAYER
        #momento (em milissegundos) do ultimo dano
        #comeca negativo para o jogador nao comecar o jogo invencivel
        self.ultimo_dano = -TEMPO_INVENCIVEL
        #fundo do painel, no mesmo estilo do placar e do cronometro
        self.painel = pygame.Surface((LARGURA_PAINEL_VIDA, ALTURA_PAINEL_VIDA), pygame.SRCALPHA)
        area = pygame.Rect(0, 0, LARGURA_PAINEL_VIDA, ALTURA_PAINEL_VIDA)
        pygame.draw.rect(self.painel, (25, 12, 5, 190), area, border_radius=14)
        pygame.draw.rect(self.painel, (230, 150, 50, 220), area, width=2, border_radius=14)

    def estar_invencivel(self):
        #pega o tempo atual do jogo em milissegundos
        agora = pygame.time.get_ticks()
        #se ainda nao passou o tempo de invencibilidade desde o ultimo dano, esta invencivel
        if agora - self.ultimo_dano < TEMPO_INVENCIVEL:
            return True
        return False

    def levar_dano(self):
        #toca um grunhido aleatorio
        grunhido = [grunhido1, grunhido2, grunhido3, grunhido4][randint(0, 3)]
        pygame.mixer.Sound(grunhido).play()
        #se esta invencivel, o toque do inimigo nao tira vida
        if self.estar_invencivel():
            return False
        #tira uma vida e guarda o momento do dano (comeca a invencibilidade)
        self.vida -= 1
        self.ultimo_dano = pygame.time.get_ticks()
        return True

    def ganhar_vida(self):
        #recupera uma vida, sem passar do maximo
        if self.vida < VIDA_PLAYER:
            self.vida += 1

    def estar_vivo(self):
        if self.vida > 0:
            return True
        return False

    def mostrar_jogador(self):
        #se nao esta invencivel, o jogador aparece normalmente
        if not self.estar_invencivel():
            return True
        #se esta invencivel, aparece e some a cada 100 milissegundos (pisca)
        if pygame.time.get_ticks() // 100 % 2 == 0:
            return True
        return False

    def desenhar_coracao(self, tela, x, y, cor):
        #um coracao feito de dois circulos em cima e um triangulo embaixo
        pygame.draw.circle(tela, cor, (x - 6, y - 4), 7)
        pygame.draw.circle(tela, cor, (x + 6, y - 4), 7)
        pygame.draw.polygon(tela, cor, [(x - 13, y - 1), (x + 13, y - 1), (x, y + 14)])

    def desenhar(self, tela):
        #desenha o fundo do painel
        tela.blit(self.painel, (X_PAINEL_VIDA, Y_PAINEL_VIDA))
        #desenha um coracao para cada vida possivel
        for i in range(VIDA_PLAYER):
            x = X_PAINEL_VIDA + 30 + i * 35
            y = Y_PAINEL_VIDA + 22
            if i < self.vida:
                cor = (220, 30, 30)   #vermelho: vida que tem
            else:
                cor = (70, 70, 70)    #cinza: vida perdida
            self.desenhar_coracao(tela, x, y, cor)
