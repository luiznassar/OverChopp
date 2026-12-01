#é um arquivo para alternar ele e com o menu na main, o jogo começa executando o menu e dps é só executar o rodar jogo
import pygame
from colisoes import colisao_canto
from game_content.movimentacao_personagem import player
from game_content.movimentacao_inimigos import Inimigo
from constant import SCREEN, WIDTH, HEIGHT, CLOCK, VEL_PLAYER, FPS
from game_content.mapa import IMAGEM_MAPA
from coletaveis import Coletavel, Cerveja, Energetico, Espetinho     


def rodar_jogo():
    baixo = False
    direita = False
    esquerda = False
    cima = False
    #inicializa o pygame
    pygame.init()
    
    #cria o objeto player chamando a classe player e passando as posicoes iniciais do player na tela
    jogador = player(WIDTH // 2, (HEIGHT // 2) + 60)
    # cria os tres inimigos
    inimigos = [
        Inimigo(1, 2),
        Inimigo(1, 24),
        Inimigo(14, 24)
    ]
    
    #loop principal do jogo
    mapa = IMAGEM_MAPA
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        #verifica se as teclas W, S, A ou D estão pressionadas e chama a função de movimentação correspondente
        if cima:
            jogador.movimentacao(0, -1)
        if baixo:
            jogador.movimentacao(0, 1)
        if esquerda:
            jogador.movimentacao(-1, 0)
        if direita:
            jogador.movimentacao(1, 0)

        #verifica colisao com os cantos da tela(posteriormente adaptada para colisao com paredes do mapa)
        cima, baixo, esquerda, direita = colisao_canto(cima,baixo,esquerda,direita,jogador)

        
        #pega o estado atual do teclado
        keys = pygame.key.get_pressed()
        #verifica se a tecla W, S, A ou D está pressionada e atualiza a direção do movimento do jogador
        if keys[pygame.K_w]:
            baixo = False
            direita = False
            esquerda = False
            cima = True
        if keys[pygame.K_s]:
            baixo = True
            direita = False
            esquerda = False
            cima = False
        if keys[pygame.K_a]:
            baixo = False
            direita = False
            esquerda = True
            cima = False
        if keys[pygame.K_d]:
            baixo = False
            direita = True
            esquerda = False
            cima = False
        
        # movimenta os tres inimigos
        for inimigo in inimigos:
            inimigo.movimentacao(jogador)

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
        
        #atualiza a tela
        pygame.display.flip()# Atualiza a tela

        #controla o fps
        CLOCK.tick(FPS)