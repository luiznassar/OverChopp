import pygame 
from constant import VIDA_PLAYER, TEMPO_INVENCIVEL # tempo_invencivel = 2000

class SistemaVida:
    def __init__(self): #self sempre é chamado quando uma classe é criada
        self.vida = VIDA_PLAYER
        self.ultimo_dano = -TEMPO_INVENCIVEL #negativo, pois quando subtraido do tempo(mesmo sendo zero) fica - (-2000) = 2000, já pode receber dano já no começo do jogo

    def estar_invencivel(self):
        agora = pygame.time.get_ticks() #pega o tempo atual do jogo em miliseg 
        if agora - self.ultimo_dano < TEMPO_INVENCIVEL: #se o tempo atual - o ultimo dano for menor que o tempo de invencibilidade, então está invencivel
            return True
        else: #não está invencivel, pode tomar dano
            return False 

    def levar_dano(self):
        if  not self.estar_invencivel(): #só fica um período invencivel quando leva dano, se nao está entao não levou dano
            return False    
        self.vida -= 1 #estava invencivel por um periodo pois tinha tomado dano 
        self.ultimo_dano = pygame.time.get_ticks() #atualiza quando foi o ultimo dano (depois vai entrar em estar_invencivel)
        return True 

    def estar_vivo(self):
        if self.vida > 0:
            return True
        return False

    def jogador_piscar(self):
        if  not self.estar_invencivel():
            return True #nao levou dano, enato o jogador é desenhado 
        if (pygame.time.get_ticks() // 100 % 2 == 0):
            return True #desenha o jogador 
        return False 

    def desenhar_coracao(self, tela, x, y, cor):
        pygame.draw.circle(tela, cor, (x - 6, y - 4), 7)
        pygame.draw.circle(tela, cor, (x + 6, y - 4), 7)
        pygame.draw.polygon(tela, cor, [(x - 13, y - 1), (x + 13, y - 1), (x, y + 14)])

    def desenhar(self, tela):
        for i in range(VIDAS_INICIAIS):
            x = 30 + i * 35
            y = 25
            if i < self.vidas:
                cor = (220, 30, 30)   # coracao cheio
            else:
                cor = (70, 70, 70)    # coracao perdido
            self.desenhar_coracao(tela, x, y, cor)
