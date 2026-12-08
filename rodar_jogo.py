#é um arquivo para alternar ele e com o menu na main, o jogo começa executando o menu e dps é só executar o rodar jogo
import pygame
from colisoes import colisao_paredes
from game_content.movimentacao_personagem import player
from game_content.movimentacao_inimigos import Inimigo
from constant import SCREEN, WIDTH, HEIGHT, CLOCK, VEL_PLAYER, FPS
from game_content.mapa import IMAGEM_MAPA
from coletaveis import criar_item, coletar, carregar_icone, TextoFlutuante, TIPOS, Cerveja
from game_content.mapa import MATRIZ_MAPA, TAMANHO_TILE, OFFSET_X, OFFSET_Y
from soundtrack.musica import musica_fundo, musica_slomo, MusicaDupla, efeito_click, efeito_drink, efeito_comer, vidro
from game_content.menu import menu_pausa
from game_content.sistema_de_vida import SistemaVida

QUANTIDADE_ITENS = 5


def criar_painel(largura, altura):
    #fundo semitransparente com cantos arredondados e borda fina
    painel = pygame.Surface((largura, altura), pygame.SRCALPHA)
    area = pygame.Rect(0, 0, largura, altura)
    pygame.draw.rect(painel, (25, 12, 5, 190), area, border_radius=14)
    pygame.draw.rect(painel, (230, 150, 50, 220), area, width=2, border_radius=14)
    return painel


#fundos do placar e do cronometro
PAINEL_PLACAR = criar_painel(540, 48)
PAINEL_TEMPO = criar_painel(140, 48)


def desenhar_relogio(tela, centro_x, centro_y):
    #icone de relogio desenhado com formas: circulo, botao e dois ponteiros
    cor = (255, 255, 255)
    pygame.draw.circle(tela, cor, (centro_x, centro_y), 13, 2)
    pygame.draw.line(tela, cor, (centro_x, centro_y - 17), (centro_x, centro_y - 13), 2)
    pygame.draw.line(tela, cor, (centro_x, centro_y), (centro_x, centro_y - 8), 2)
    pygame.draw.line(tela, cor, (centro_x, centro_y), (centro_x + 6, centro_y), 2)


def desenhar_placar(tela, jogador, icones, fonte, tempo_jogo):
    #painel com o icone, o nome e a contagem de cada coletavel
    tela.blit(PAINEL_PLACAR, (10, 6))
    x = 22
    for tipo in TIPOS:
        tela.blit(icones[tipo.nome], (x, 14))
        texto = tipo.titulo + ": " + str(jogador.coletados[tipo.nome])
        tela.blit(fonte.render(texto, True, (255, 255, 255)), (x + 38, 21))
        x += 175

    #cronometro no canto direito, com o icone de relogio, no formato mm:ss
    minutos = int(tempo_jogo // 60)
    segundos = int(tempo_jogo % 60)
    texto_tempo = str(minutos).zfill(2) + ":" + str(segundos).zfill(2)
    tela.blit(PAINEL_TEMPO, (WIDTH - 160, 6))
    desenhar_relogio(tela, WIDTH - 160 + 28, 30)
    tela.blit(fonte.render(texto_tempo, True, (255, 255, 255)), (WIDTH - 160 + 54, 21))


def desenhar_texto_sombra(tela, texto, fonte, cor, centro):
    sombra = fonte.render(texto, True, (0, 0, 0))
    imagem = fonte.render(texto, True, cor)
    area = imagem.get_rect(center=centro)
    tela.blit(sombra, (area.x + 2, area.y + 2))
    tela.blit(imagem, area)


def desenhar_status_jogador(tela, jogador, icone_cerveja, fonte):
    topo = jogador.rect.bottom - jogador.imagem.get_height()
    centro_x = jogador.rect.centerx

    if jogador.bebado:
        if (pygame.time.get_ticks() // 300) % 2 == 0:
            desenhar_texto_sombra(tela, "Bêbado", fonte, (255, 100, 255), (centro_x, topo - 14))
    elif jogador.doses > 0:
        texto = str(jogador.doses) + "/3"
        sombra = fonte.render(texto, True, (0, 0, 0))
        imagem = fonte.render(texto, True, (255, 255, 255))
        largura = icone_cerveja.get_width() + 4 + imagem.get_width()
        x = centro_x - largura // 2
        y = topo - icone_cerveja.get_height() - 2
        texto_y = y + (icone_cerveja.get_height() - imagem.get_height()) // 2
        tela.blit(icone_cerveja, (x, y))
        tela.blit(sombra, (x + icone_cerveja.get_width() + 6, texto_y + 2))
        tela.blit(imagem, (x + icone_cerveja.get_width() + 4, texto_y))


def rodar_jogo():
    # devolve (resultado, dados_partida), com dados_partida = {"coletados": ..., "tempo": ...}. O resultado pode ser "perdeu", "reiniciar", "menu" ou "sair".
    # quem decide o que fazer depois (mostrar game over, voltar ao menu...) e a main.py
    dt = 0
    #inicializa o pygame
    pygame.init()
    pygame.mixer.init()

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

    #cria o sistema de vida do jogador (comeca com 3 vidas)
    vida = SistemaVida()
    #o jogador guarda o sistema de vida, para o espetinho conseguir curar
    jogador.vida = vida

    # cria os tres inimigos
    inimigo1 = Inimigo(8, 19, "imagens/inimigo_1")
    inimigo2 = Inimigo(8, 105, "imagens/inimigo_2")
    inimigo3 = Inimigo(54, 25, "imagens/inimigo_3")

    # lista dos inimigos
    inimigos = [inimigo1, inimigo2, inimigo3]

    #cria os coletaveis e as fontes
    itens = []
    for i in range(QUANTIDADE_ITENS):
        itens.append(criar_item(posicoes_livres, itens_existentes=itens))
    fonte = pygame.font.SysFont(None, 28)
    fonte_efeito = pygame.font.SysFont(None, 32)
    fonte_status = pygame.font.SysFont(None, 28, bold=True)

    #icones do placar, textos que sobem ao coletar e tempo de jogo
    icones = {}
    for tipo in TIPOS:
        icones[tipo.nome] = carregar_icone(tipo, 32)
    icone_cerveja_jogador = carregar_icone(Cerveja, 22)
    textos_flutuantes = []
    tempo_jogo = 0
    ultimo_aumento = 0

    #carrega a vinheta uma vez so, antes do loop
    vinheta_bebado = pygame.image.load("imagens/vinheta_1366x768.png").convert_alpha()

    #loop principal do jogo
    mapa = IMAGEM_MAPA
    #para a musica que estava tocando no menu, se houver
    pygame.mixer.stop()
    #toca efeito vidro
    pygame.mixer.Sound(vidro).play()
    #espera 1 segundo antes de comecar o jogo, para o jogador se preparar
    pygame.time.delay(2000)
    musica = MusicaDupla(musica_fundo, musica_slomo, volume=0.9, velocidade_fade=2.0)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.mixer.stop()
                return "sair", {"coletados": jogador.coletados, "tempo": tempo_jogo}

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
                    #o tempo parado tambem nao gasta a invencibilidade
                    vida.ultimo_dano += duracao_pausa
                else:
                    #reiniciar, voltar ao menu ou sair
                    pygame.mixer.stop()
                    return escolha, {"coletados": jogador.coletados, "tempo": tempo_jogo}

        #desliga os efeitos dos coletaveis quando o tempo acaba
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
            cima, baixo = baixo, cima
            esquerda, direita = direita, esquerda
        else:
            musica.trocar("normal")

        #verifica se a tecla W/seta cima, S/seta baixo, A/seta esquerda ou D/seta dreita está pressionada e atualiza a direção do movimento do jogador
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
                #o toque so tira vida se o jogador nao estiver invencivel
                if vida.levar_dano():
                    #volta o jogador para a posicao inicial (os itens coletados continuam)
                    jogador.rect.x = WIDTH // 2
                    jogador.rect.y = (HEIGHT // 2) + 60
                    #recria os inimigos nas posicoes iniciais
                    inimigo1 = Inimigo(8, 19, "imagens/inimigo_1")
                    inimigo2 = Inimigo(8, 105, "imagens/inimigo_2")
                    inimigo3 = Inimigo(54, 25, "imagens/inimigo_3")
                    inimigos = [inimigo1, inimigo2, inimigo3]

                    # recupera os aumentos de velocidade anteriores
                    for inimigo in inimigos:
                        inimigo.vel += (ultimo_aumento // 60) * 0.5

                    #para de verificar, porque os inimigos foram trocados
                    break

        #se as vidas acabaram, o jogo termina como antes
        if not vida.estar_vivo():
            pygame.mixer.stop()
            return "perdeu", {"coletados": jogador.coletados, "tempo": tempo_jogo}

        #verifica se o jogador pegou algum coletavel e coloca um novo no lugar
        restantes = []
        for indice, item in enumerate(itens):
            if jogador.rect.colliderect(item.rect):
                #o efeito de cada item esta no aplicar_efeito dele
                coletar(jogador, item)
                #cria um "+1" que sobe a partir do lugar do item
                texto = "+1 " + item.titulo
                textos_flutuantes.append(TextoFlutuante(texto, item.rect.centerx, item.rect.top, item.cor, fonte_efeito))
                existentes = restantes + itens[indice + 1:]
                restantes.append(criar_item(posicoes_livres, itens_existentes=existentes))
            else:
                restantes.append(item)
        itens = restantes

        #atualiza os textos que sobem e tira os que ja sumiram
        textos_ativos = []
        for texto_flut in textos_flutuantes:
            texto_flut.atualizar(dt)
            if not texto_flut.acabou():
                textos_ativos.append(texto_flut)
        textos_flutuantes = textos_ativos

        #soma o tempo de jogo (na pausa o loop para, entao ele nao conta)
        tempo_jogo += dt
        # aumenta a velocidade dos inimigos a cada minuto
        if tempo_jogo - ultimo_aumento >= 60:

            for inimigo in inimigos:
                inimigo.vel += 0.5

            ultimo_aumento += 60

        #preenche a tela com a cor preta
        SCREEN.fill((0, 0, 0))

        #desenha o mapa na tela
        SCREEN.blit(mapa, (0, 0))

        #desenha os coletaveis
        for item in itens:
            item.desenhar(SCREEN)

        #coloca o jogador na tela (enquanto esta invencivel, ele pisca)
        if vida.mostrar_jogador():
            jogador.desenhar(SCREEN)

        # desenha os tres inimigos
        for inimigo in inimigos:
            inimigo.desenhar(SCREEN)

        desenhar_status_jogador(SCREEN, jogador, icone_cerveja_jogador, fonte_status)

        #desenha os "+1" por cima de tudo que esta no mapa
        for texto_flut in textos_flutuantes:
            texto_flut.desenhar(SCREEN)

        #placar com icones e cronometro
        desenhar_placar(SCREEN, jogador, icones, fonte, tempo_jogo)

        #coracoes das vidas, a esquerda do cronometro
        vida.desenhar(SCREEN)

        if jogador.bebado:
            #coloca o efeito de vinheta por cima da tela
            SCREEN.blit(vinheta_bebado, (0, 0))

        #desenha a lamparina da direita do mapa, por cima de tudo, para dar a sensacao de que o jogador esta dentro do mapa
        lamparina = pygame.image.load("imagens/lamparina_direita.png").convert_alpha()
        lamparina = pygame.transform.smoothscale(lamparina, (72, 62))
        SCREEN.blit(lamparina, (1214, 293))
        topo_bar = pygame.image.load("imagens/topo_bar.png").convert_alpha()
        SCREEN.blit(topo_bar, (550, 249))
        lamp = pygame.image.load("imagens/lamparina_esquerda.png").convert_alpha()
        lamp = lamp.subsurface(lamp.get_bounding_rect()).copy()   # remove a margem transparente
        lamp = pygame.transform.smoothscale(lamp, (58, 40))

        # no desenho
        SCREEN.blit(lamp, (93, 309))

        #desenha caixas de colisao do mapa
        #for linha in range(len(MATRIZ_MAPA)):
        #    for coluna in range(len(MATRIZ_MAPA[linha])):
        #        if MATRIZ_MAPA[linha][coluna] == 1:
        #            x = OFFSET_X + coluna * TAMANHO_TILE
        #            y = OFFSET_Y + linha * TAMANHO_TILE
        #            pygame.draw.rect(SCREEN, (255, 0, 0), (x, y, TAMANHO_TILE, TAMANHO_TILE), 1)  
        #desenha hitbox do jogador
        #pygame.draw.rect(SCREEN, (0, 255, 0), jogador.rect, 1)
     
        musica.update(dt)
        #atualiza a tela
        pygame.display.flip()
        # tempo em segundos desde o último frame (limitado para nao dar salto depois de uma pausa)
        dt = min(CLOCK.tick(FPS) / 1000, 0.1)