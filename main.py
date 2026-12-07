import pygame
from game_content.movimentacao_personagem import player
from constant import SCREEN, WIDTH, HEIGHT, CLOCK, VEL_PLAYER, FPS
from rodar_jogo import rodar_jogo
from soundtrack.musica import musica_fundo, vidro, efeito_click, efeito_drink, efeito_comer, MusicaDupla, restaurante
from colisoes import colisao_paredes
from game_content.menu import menu_principal, tela_game_over


pygame.init()
pygame.mixer.init()
pygame.display.set_caption("OverChopp")

# estado atual do programa: "menu", "jogando" ou "sair"
estado = "menu"

while estado != "sair":

    if estado == "menu":
            # toca a musica do menu
        pygame.mixer.music.load("soundtrack/musica_menu.mp3")
        pygame.mixer.music.set_volume(0.8)
        pygame.mixer.music.play(-1)

        escolha = menu_principal(SCREEN, CLOCK)

        # para a musica ao sair do menu
        pygame.mixer.music.stop()
        
        
        if escolha == "jogar":
            estado = "jogando"
        else:
            estado = "sair"

    elif estado == "jogando":
        # roda uma partida; ela devolve como terminou e quantos itens foram coletados
        resultado, pontos = rodar_jogo()

        # se o jogador perdeu, mostra a tela de game over e usa a escolha dele
        if resultado == "perdeu":
            resultado = tela_game_over(SCREEN, CLOCK, pontos)

        if resultado == "reiniciar":
            estado = "jogando"
        elif resultado == "menu":
            estado = "menu"
        else:
            estado = "sair"

pygame.quit()
