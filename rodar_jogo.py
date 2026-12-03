#é um arquivo para alternar ele e com o menu na main, o jogo começa executando o menu e dps é só executar o rodar jogo
import pygame
from colisoes import colisao_paredes
from game_content.movimentacao_personagem import player
from game_content.movimentacao_inimigos import Inimigo
from constant import SCREEN, WIDTH, HEIGHT, CLOCK, VEL_PLAYER, FPS
from game_content.mapa import IMAGEM_MAPA
from coletaveis import Coletavel, Cerveja, Energetico, Espetinho 
from game_content.mapa import MATRIZ_MAPA, TAMANHO_TILE, OFFSET_X, OFFSET_Y


def rodar_jogo():
    #inicializa o pygame
    pygame.init()
    
    posicoes_livres = []
    for y in range(len(MATRIZ_MAPA)):
        for x in range(len(MATRIZ_MAPA[y])):
            if MATRIZ_MAPA[y][x] == 0:
                posicoes_livres.append((x, y))
    #cria o objeto player chamando a classe player e passando as posicoes iniciais do player na tela
    jogador = player(WIDTH // 2, (HEIGHT // 2) + 60)
    
    # cria os tres inimigos
    inimigo1 = Inimigo(1, 2, "imagens/inimigo_1")
    inimigo2 = Inimigo(1, 24, "imagens/inimigo_2")
    inimigo3 = Inimigo(14, 24, "imagens/inimigo_3")

    # lista dos inimigos
    inimigos = [inimigo1, inimigo2, inimigo3]
    
    #loop principal do jogo
    mapa = IMAGEM_MAPA
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        
        #pega o estado atual do teclado
        keys = pygame.key.get_pressed()
        lista_colisoes = colisao_paredes(jogador)
        
        #verifica se a tecla W, S, A ou D está pressionada e atualiza a direção do movimento do jogador
        if keys[pygame.K_w] and "cima" not in lista_colisoes and "cima e esquerda" not in lista_colisoes and "cima e direita" not in lista_colisoes:
            jogador.movimentacao(0, -1)
        if keys[pygame.K_s] and "baixo" not in lista_colisoes and "baixo e esquerda" not in lista_colisoes and "baixo e direita" not in lista_colisoes:
            jogador.movimentacao(0, 1)
        if keys[pygame.K_a] and "esquerda" not in lista_colisoes and "cima e esquerda" not in lista_colisoes and "baixo e esquerda" not in lista_colisoes:
            jogador.movimentacao(-1, 0)
        if keys[pygame.K_d] and "direita" not in lista_colisoes and "cima e direita" not in lista_colisoes and "baixo e direita" not in lista_colisoes:
            jogador.movimentacao(1, 0)
        
        # movimenta os tres inimigos
        for inimigo in inimigos:
            inimigo.movimentacao(jogador, inimigos)

        # verifica a colisao entre jogador e inimigos
        for inimigo in inimigos:

            if inimigo.rect.colliderect(jogador.rect):
                print("Voce perdeu!")
                return
        
        #preenche a tela com a cor preta
        SCREEN.fill((0, 0, 0))

        
        #desenha o mapa na tela
        SCREEN.blit(mapa, (0, 0))
        
        #coloca o jogador na tela
        jogador.desenhar(SCREEN)

        # desenha os tres inimigos
        for inimigo in inimigos:
            inimigo.desenhar(SCREEN)
        
        #VISUALIZAR COLISÃO PAREDES(so apagar dps)
        for y in range(len(MATRIZ_MAPA)):
            for x in range(len(MATRIZ_MAPA[y])):
                if MATRIZ_MAPA[y][x] == 1:
                    pygame.draw.rect(SCREEN, (0, 0, 255), (OFFSET_X + x * TAMANHO_TILE, OFFSET_Y + y * TAMANHO_TILE, TAMANHO_TILE, TAMANHO_TILE))
        
        #VISUALIZAR QUADRADO COLISÃO JOGADOR(so apagar dps)
        pygame.draw.rect(SCREEN, (255, 0, 0), jogador.rect, 2)

        #atualiza a tela
        pygame.display.flip()# Atualiza a tela

        #controla o fps
        CLOCK.tick(FPS)