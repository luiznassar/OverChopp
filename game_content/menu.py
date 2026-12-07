import os
import pygame
from coletaveis import TIPOS, carregar_icone
from constant import VIDA_PLAYER, TEMPO_INVENCIVEL, DURACAO_BEBEDEIRA
from soundtrack.musica import efeito_click, efeito_gameover

DOURADO = (255, 190, 40)
MARROM = (110, 45, 10)
CREME = (245, 235, 215)
CINZA = (190, 180, 165)
VERMELHO = (230, 40, 30)
PRETO = (0, 0, 0)

# se a fonte não estiver instalada, o pygame usa a fonte padrão
FONTE_TITULO = "colonna mt"
FONTE_TEXTO = "garamond"

PASTA_RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CAMINHO_LOGO = os.path.join(PASTA_RAIZ, "imagens", "logo.png")
CAMINHO_MAPA = os.path.join(PASTA_RAIZ, "imagens", "mapa_bar.png")
CAMINHO_MUSICA_MENU = os.path.join(PASTA_RAIZ, "soundtrack", "musica_menu.mp3")

INTENSIDADE_BLUR = 8      # maior = mais borrado
INTENSIDADE_ESCURO = 110  # de 0 a 255


def carregar_imagem(caminho, tamanho=None):
    """Devolve None se o arquivo não existir."""
    try:
        imagem = pygame.image.load(caminho).convert_alpha()
    except (pygame.error, FileNotFoundError):
        return None
    if tamanho:
        imagem = pygame.transform.smoothscale(imagem, tamanho)
    return imagem


def carregar_logo(escala=2):
    logo = carregar_imagem(CAMINHO_LOGO)
    if logo is None:
        return None
    # corta a margem transparente para centralizar e amplia sem suavizar (pixel art)
    logo = logo.subsurface(logo.get_bounding_rect()).copy()
    largura, altura = logo.get_size()
    return pygame.transform.scale(logo, (largura * escala, altura * escala))


def desfocar(superficie, intensidade=INTENSIDADE_BLUR):
    largura, altura = superficie.get_size()
    pequena = pygame.transform.smoothscale(
        superficie.convert(),
        (max(1, largura // intensidade), max(1, altura // intensidade)),
    )
    return pygame.transform.smoothscale(pequena, (largura, altura))


def escurecer(superficie, intensidade=INTENSIDADE_ESCURO):
    resultado = superficie.copy()
    veu = pygame.Surface(resultado.get_size())
    veu.fill(PRETO)
    veu.set_alpha(intensidade)
    resultado.blit(veu, (0, 0))
    return resultado


def fundo_do_mapa(tamanho):
    mapa = carregar_imagem(CAMINHO_MAPA, tamanho)
    if mapa is None:
        return None
    return escurecer(desfocar(mapa))


def fundo_do_jogo(tela):
    return escurecer(desfocar(tela.copy()))


def desenhar_texto(tela, texto, fonte, cor, centro):
    superficie = fonte.render(texto, True, cor)
    retangulo = superficie.get_rect(center=centro)
    tela.blit(superficie, retangulo)
    return retangulo


def icone_coracao(tamanho, cor=(220, 30, 30)):
    # mesmo desenho do coração do sistema de vida, em alta resolução para ficar suave
    ampliado = tamanho * 4
    k = ampliado / 28
    superficie = pygame.Surface((ampliado, ampliado), pygame.SRCALPHA)
    pygame.draw.circle(superficie, cor, (int(8 * k), int(8 * k)), int(7 * k))
    pygame.draw.circle(superficie, cor, (int(20 * k), int(8 * k)), int(7 * k))
    pygame.draw.polygon(superficie, cor, [(1 * k, 11 * k), (27 * k, 11 * k), (14 * k, 26 * k)])
    return pygame.transform.smoothscale(superficie, (tamanho, tamanho))


def icone_relogio(tamanho, cor=CREME):
    # mesmo desenho do relógio do cronômetro
    ampliado = tamanho * 4
    k = ampliado / 32
    espessura = max(1, int(2 * k))
    cx, cy = 16 * k, 18 * k
    superficie = pygame.Surface((ampliado, ampliado), pygame.SRCALPHA)
    pygame.draw.circle(superficie, cor, (int(cx), int(cy)), int(13 * k), espessura)
    pygame.draw.line(superficie, cor, (cx, cy - 17 * k), (cx, cy - 13 * k), espessura)
    pygame.draw.line(superficie, cor, (cx, cy), (cx, cy - 8 * k), espessura)
    pygame.draw.line(superficie, cor, (cx, cy), (cx + 6 * k, cy), espessura)
    return pygame.transform.smoothscale(superficie, (tamanho, tamanho))


def formatar_tempo(segundos):
    return f"{int(segundos // 60):02d}:{int(segundos % 60):02d}"


def montar_resumo(altura, coletados, tempo):
    """Linha com a contagem de cada coletável e o tempo de jogo, sem painel."""
    fonte = pygame.font.SysFont(FONTE_TEXTO, int(altura * 0.055))
    tamanho = int(altura * 0.06)
    distancia_icone = 10
    espaco = int(altura * 0.05)

    itens = [(carregar_icone(tipo, tamanho), f"{tipo.titulo}: {coletados.get(tipo.nome, 0)}")
             for tipo in TIPOS]
    itens.append((icone_relogio(tamanho), formatar_tempo(tempo)))

    textos = [fonte.render(texto, True, CREME) for _, texto in itens]
    largura = sum(tamanho + distancia_icone + t.get_width() for t in textos)
    largura += espaco * (len(itens) - 1)

    resumo = pygame.Surface((largura, tamanho), pygame.SRCALPHA)
    x = 0
    for (icone, _), texto in zip(itens, textos):
        resumo.blit(icone, (x, 0))
        resumo.blit(texto, (x + tamanho + distancia_icone, (tamanho - texto.get_height()) // 2))
        x += tamanho + distancia_icone + texto.get_width() + espaco
    return resumo


def rodar_menu(tela, relogio, titulo, opcoes, logo=None, fundo=None,
               resumo=None, cor_titulo=DOURADO, ao_esc=None):
    """
    Devolve o texto da opção escolhida. Se a janela for fechada, devolve a última opção.

    logo:   imagem usada no lugar do título em texto
    fundo:  imagem do tamanho da tela (sem ela, fundo preto)
    resumo: imagem exibida abaixo do título
    ao_esc: opção devolvida quando o jogador aperta ESC
    """
    largura, altura = tela.get_size()
    fonte_titulo = pygame.font.SysFont(FONTE_TITULO, int(altura * 0.125))
    fonte_opcao = pygame.font.SysFont(FONTE_TEXTO, int(altura * 0.068))
    som_click = pygame.mixer.Sound(efeito_click)

    espaco = int(altura * 0.105)
    if logo:
        y_logo = int(altura * 0.16)
        y_inicial = y_logo + logo.get_height() + int(altura * 0.14)
    else:
        y_inicial = int(altura * 0.46)

    posicoes = [(largura // 2, y_inicial + i * espaco) for i in range(len(opcoes))]
    retangulos = []
    for i, texto in enumerate(opcoes):
        sup = fonte_opcao.render(texto, True, CREME)
        retangulos.append(sup.get_rect(center=posicoes[i]).inflate(70, 24))

    selecionada = 0
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return opcoes[-1]

            if evento.type == pygame.KEYDOWN:
                som_click.play()
                if evento.key in (pygame.K_UP, pygame.K_w):
                    selecionada = (selecionada - 1) % len(opcoes)
                elif evento.key in (pygame.K_DOWN, pygame.K_s):
                    selecionada = (selecionada + 1) % len(opcoes)
                elif evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                    return opcoes[selecionada]
                elif evento.key == pygame.K_ESCAPE and ao_esc:
                    return ao_esc

            if evento.type == pygame.MOUSEMOTION:
                for i, ret in enumerate(retangulos):
                    if ret.collidepoint(evento.pos):
                        selecionada = i
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                for i, ret in enumerate(retangulos):
                    if ret.collidepoint(evento.pos):
                        return opcoes[i]

        if fundo:
            tela.blit(fundo, (0, 0))
        else:
            tela.fill(PRETO)

        if logo:
            tela.blit(logo, logo.get_rect(midtop=(largura // 2, y_logo)))
        else:
            desenhar_texto(tela, titulo, fonte_titulo, cor_titulo,
                           (largura // 2, int(altura * 0.22)))

        if resumo:
            tela.blit(resumo, resumo.get_rect(center=(largura // 2, int(altura * 0.34))))

        for i, texto in enumerate(opcoes):
            if i == selecionada:
                pygame.draw.rect(tela, MARROM, retangulos[i], border_radius=12)
                pygame.draw.rect(tela, DOURADO, retangulos[i], width=3, border_radius=12)
                cor = DOURADO
            else:
                cor = CREME
            desenhar_texto(tela, texto, fonte_opcao, cor, posicoes[i])

        pygame.display.flip()
        relogio.tick(60)


def tela_instrucoes(tela, relogio, fundo=None):
    """Qualquer tecla ou clique volta ao menu. Devolve "sair" se a janela for fechada."""
    largura, altura = tela.get_size()
    fonte_titulo = pygame.font.SysFont(FONTE_TITULO, int(altura * 0.09))
    fonte_texto = pygame.font.SysFont(FONTE_TEXTO, int(altura * 0.05))

    tamanho_icone = int(altura * 0.055)
    distancia_icone = 14
    icones = {tipo.nome: carregar_icone(tipo, tamanho_icone) for tipo in TIPOS}
    coracao = icone_coracao(tamanho_icone)

    bebedeira = f"{DURACAO_BEBEDEIRA / 1000:.1f}".replace(".", ",")
    linhas = [
        (None, "Setas ou WASD: mover o personagem."),
        (coracao, f"Fuja dos inimigos: cada toque tira 1 de suas {VIDA_PLAYER} vidas."),
        (None, f"Após levar dano, você volta ao início e fica {TEMPO_INVENCIVEL // 1000} segundos invencível."),
        (icones["cerveja"], f"Cerveja: 3 doses invertem seus controles por {bebedeira} segundos."),
        (icones["energetico"], "Energético: velocidade extra por 5 segundos."),
        (icones["espetinho"], "Espetinho: recupera 1 vida."),
        (None, "ESC: pausar o jogo."),
    ]

    textos = [fonte_texto.render(texto, True, CREME) for _, texto in linhas]
    deslocamento_texto = tamanho_icone + distancia_icone
    x_bloco = (largura - (deslocamento_texto + max(t.get_width() for t in textos))) // 2

    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            if evento.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                return None

        if fundo:
            tela.blit(fundo, (0, 0))
        else:
            tela.fill(PRETO)

        desenhar_texto(tela, "INSTRUÇÕES", fonte_titulo, DOURADO, (largura // 2, int(altura * 0.14)))
        for i, ((icone, _), texto) in enumerate(zip(linhas, textos)):
            y = int(altura * 0.30) + i * int(altura * 0.085)
            if icone:
                tela.blit(icone, icone.get_rect(midleft=(x_bloco, y)))
            tela.blit(texto, texto.get_rect(midleft=(x_bloco + deslocamento_texto, y)))
        desenhar_texto(tela, "Pressione qualquer tecla para voltar", fonte_texto,
                       CINZA, (largura // 2, int(altura * 0.92)))

        pygame.display.flip()
        relogio.tick(60)


def menu_principal(tela, relogio):
    """Devolve "jogar" ou "sair". A música do menu toca enquanto ele estiver aberto."""
    logo = carregar_logo()
    fundo = fundo_do_mapa(tela.get_size())

    pygame.mixer.music.load(CAMINHO_MUSICA_MENU)
    pygame.mixer.music.set_volume(0.8)
    pygame.mixer.music.play(-1)

    try:
        while True:
            escolha = rodar_menu(tela, relogio, "OverChopp",
                                 ["Jogar", "Instruções", "Sair"],
                                 logo=logo, fundo=fundo)
            if escolha == "Instruções":
                if tela_instrucoes(tela, relogio, fundo) == "sair":
                    return "sair"
            elif escolha == "Jogar":
                return "jogar"
            else:
                return "sair"
    finally:
        pygame.mixer.music.stop()


def menu_pausa(tela, relogio):
    """Devolve "continuar", "reiniciar", "menu" ou "sair"."""
    escolha = rodar_menu(tela, relogio, "PAUSADO",
                         ["Continuar", "Reiniciar", "Menu principal", "Sair"],
                         fundo=fundo_do_jogo(tela), ao_esc="Continuar")
    return {
        "Continuar": "continuar",
        "Reiniciar": "reiniciar",
        "Menu principal": "menu",
        "Sair": "sair",
    }[escolha]


def tela_game_over(tela, relogio, dados_partida=None):
    """
    Devolve "reiniciar", "menu" ou "sair".
    dados_partida: {"coletados": {nome do coletável: quantidade}, "tempo": segundos}
    """
    pygame.mixer.Sound(efeito_gameover).play()
    resumo = None
    if dados_partida:
        resumo = montar_resumo(tela.get_height(), dados_partida["coletados"], dados_partida["tempo"])

    escolha = rodar_menu(tela, relogio, "GAME OVER",
                         ["Jogar de novo", "Menu principal", "Sair"],
                         fundo=fundo_do_jogo(tela), resumo=resumo,
                         cor_titulo=VERMELHO)
    return {
        "Jogar de novo": "reiniciar",
        "Menu principal": "menu",
        "Sair": "sair",
    }[escolha]


# teste isolado, a partir da raiz do projeto: python -m game_content.menu
if __name__ == "__main__":
    pygame.init()
    tela = pygame.display.set_mode((1366, 768))
    pygame.display.set_caption("OverChopp - Menu")
    relogio = pygame.time.Clock()

    print("Menu principal:", menu_principal(tela, relogio))
    print("Pausa:", menu_pausa(tela, relogio))
    dados = {"coletados": {"cerveja": 4, "energetico": 2, "espetinho": 1}, "tempo": 95.4}
    print("Game over:", tela_game_over(tela, relogio, dados))

    pygame.quit()