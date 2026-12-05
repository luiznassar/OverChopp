#é um arquivo para alternar ele e com o menu na main, o jogo começa executando o menu e dps é só executar o rodar jogo
import pygame
from colisoes import colisao_paredes
from game_content.movimentacao_personagem import player
from game_content.movimentacao_inimigos import Inimigo
from constant import SCREEN, WIDTH, HEIGHT, CLOCK, VEL_PLAYER, FPS
from game_content.mapa import IMAGEM_MAPA
from coletaveis import criar_item, coletar 
from game_content.mapa import MATRIZ_MAPA, TAMANHO_TILE, OFFSET_X, OFFSET_Y
from soundtrack.musica import musica_fundo, musica_slomo, MusicaDupla
from game_content.menu import menu_pausa


def rodar_jogo():
    # devolve (resultado, pontos). O resultado pode ser "perdeu", "reiniciar", "menu" ou "sair".
    # quem decide o que fazer depois (mostrar game over, voltar ao menu...) e a main.py
    dt = 0
    #inicializa o pygame
    pygame.init()
    pygame.mixer.init()


    musica = MusicaDupla(musica_fundo, musica_slomo, volume=0.5, velocidade_fade=2.0)

    #posicoes livres em pixel, com item centralizado no tile
    posicoes_livres = []
    for linha in range(len(MATRIZ_MAPA)):
        for coluna in range(len(MATRIZ_MAPA[linha])):
            if MATRIZ_MAPA[linha][coluna] == 0:                
                x = OFFSET_X + coluna * TAMANHO_TILE + (TAMANHO_TILE - 20) // 2
                y = OFFSET_Y + linha * TAMANHO_TILE + (TAMANHO_TILE - 20) // 2
                posicoes_livres.append((x, y))

    #cria o objeto player chamando a classe player e passando as posicoes iniciais do player na tela
    jogador = player(WIDTH // 2, (HEIGHT // 2) + 60)
    
    # cria os tres inimigos
    inimigo1 = Inimigo(1, 2, "imagens/inimigo_1")
    inimigo2 = Inimigo(1, 24, "imagens/inimigo_2")
    inimigo3 = Inimigo(14, 24, "imagens/inimigo_3")

    # lista dos inimigos
    inimigos = [inimigo1, inimigo2, inimigo3]
    
    #cria os coletaveis e a fonte do placar
    itens = []
    for i in range(8):
        itens.append(criar_item(posicoes_livres))
    fonte = pygame.font.SysFont(None, 28)

    #loop principal do jogo
    mapa = IMAGEM_MAPA
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.mixer.stop()
                return "sair", 0

            #ESC abre o menu de pausa
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                inicio_pausa = pygame.time.get_ticks()
                pygame.mixer.pause()
                escolha = menu_pausa(SCREEN, CLOCK)
                if escolha == "continuar":
                    pygame.mixer.unpause()
                    #o tempo parado nao conta nos efeitos (bebedeira e energetico)
                    duracao_pausa = pygame.time.get_ticks() - inicio_pausa
                    jogador.fim_bebedeira += duracao_pausa
                    jogador.fim_turbo += duracao_pausa
                else:
                    #reiniciar, voltar ao menu ou sair
                    pygame.mixer.stop()
                    return escolha, sum(jogador.coletados.values())

        #desliga os efeitos dos coletavei quando o tempo acaba
        jogador.atualizar_efeitos()
        
        #pega o estado atual do teclado
        keys = pygame.key.get_pressed()
        lista_colisoes = colisao_paredes(jogador)

        #guarda as teclas em variaveis e, se estiver bebado, inverte os pares
        # WASD + setas direcionais
        cima = keys[pygame.K_w] or keys[pygame.K_UP]
        baixo = keys[pygame.K_s] or keys[pygame.K_DOWN]
        esquerda = keys[pygame.K_a] or keys[pygame.K_LEFT]
        direita = keys[pygame.K_d] or keys[pygame.K_RIGHT]

        if jogador.bebado:
            musica.trocar("lenta")
            cima,baixo = baixo, cima
            esquerda, direita = direita, esquerda
        else:
            musica.trocar("normal")
        
        #verifica se a tecla W, S, A ou D está pressionada e atualiza a direção do movimento do jogador
        if cima and "cima" not in lista_colisoes and "cima e esquerda" not in lista_colisoes and "cima e direita" not in lista_colisoes:
            jogador.movimentacao(0, -1)
        if baixo and "baixo" not in lista_colisoes and "baixo e esquerda" not in lista_colisoes and "baixo e direita" not in lista_colisoes:
            jogador.movimentacao(0, 1)
        if esquerda and "esquerda" not in lista_colisoes and "cima e esquerda" not in lista_colisoes and "baixo e esquerda" not in lista_colisoes:
            jogador.movimentacao(-1, 0)
        if direita and "direita" not in lista_colisoes and "cima e direita" not in lista_colisoes and "baixo e direita" not in lista_colisoes:
            jogador.movimentacao(1, 0)
        
        # movimenta os tres inimigos
        for inimigo in inimigos:
            inimigo.movimentacao(jogador, inimigos)

        # verifica a colisao entre jogador e inimigos
        for inimigo in inimigos:

            if inimigo.rect.colliderect(jogador.rect):
                pygame.mixer.stop()
                return "perdeu", sum(jogador.coletados.values())

        #verifica se o jogador pegou algum coletavel e coloca um novo no lugar
        restantes = []
        for item in itens:
            if jogador.rect.colliderect(item.rect):
                coletar(jogador, item)
                restantes.append(criar_item(posicoes_livres))
            else:
                restantes.append(item)
        itens = restantes
        
        #preenche a tela com a cor preta
        SCREEN.fill((0, 0, 0))

        #desenha o mapa na tela
        SCREEN.blit(mapa, (0, 0))

        #desenha os coletaveis
        for item in itens:
            item.desenhar(SCREEN)
        
        #coloca o jogador na tela
        jogador.desenhar(SCREEN)

        # desenha os tres inimigos
        for inimigo in inimigos:
            inimigo.desenhar(SCREEN)
        
        #placar com a contagem de cada coletavel
        texto = "Cerveja: " + str(jogador.coletados["cerveja"])
        texto += "   Energético: " + str(jogador.coletados["energetico"])
        texto += "   Espetinho: " + str(jogador.coletados["espetinho"])
        SCREEN.blit(fonte.render(texto, True, (255, 255, 255)), (10, 10))

        if jogador.bebado:
            aviso = fonte.render("BÊBADO! Controles invertidos", True, (255, 100, 255))
            SCREEN.blit(aviso, (10,40))
            #coloca o efeito de vinheta por cima da tela, com fade de 0.5 segundos
            vinheta_bebado = pygame.image.load("imagens/vinheta_1366x768.png").convert_alpha()
            SCREEN.blit(vinheta_bebado, (0, 0))

            

        #VISUALIZAR COLISÃO PAREDES(so apagar dps)
        #for y in range(len(MATRIZ_MAPA)):
        #    for x in range(len(MATRIZ_MAPA[y])):
        #        if MATRIZ_MAPA[y][x] == 1:
        #            pygame.draw.rect(SCREEN, (0, 0, 255), (OFFSET_X + x * TAMANHO_TILE, OFFSET_Y + y * TAMANHO_TILE, TAMANHO_TILE, TAMANHO_TILE))
        
        #VISUALIZAR QUADRADO COLISÃO JOGADOR(so apagar dps)
        #pygame.draw.rect(SCREEN, (255, 0, 0), jogador.rect, 2)
        musica.update(dt)
        #atualiza a tela
        pygame.display.flip()# Atualiza a tela
        dt = CLOCK.tick(FPS) / 1000  # tempo em segundos desde o último frame
