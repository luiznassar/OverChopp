# Menus do jogo: menu inicial, instrucoes, pausa e game over.
# Este arquivo fica em game_content/menu.py
import os
import pygame
from soundtrack.musica import MusicaDupla, musica_fundo, musica_slomo, efeito_click, efeito_drink, efeito_comer, efeito_gameover, restaurante, vidro

# Cores
DOURADO = (255, 190, 40)
MARROM = (110, 45, 10)
CREME = (245, 235, 215)
CINZA = (190, 180, 165)
VERMELHO = (230, 40, 30)
PRETO = (0, 0, 0)

# Fontes (precisam estar instaladas no computador; senao o pygame usa uma fonte padrao)
FONTE_TITULO = "colonna mt"
FONTE_TEXTO = "garamond"

# Imagens (a pasta "imagens" fica na raiz do projeto, uma pasta acima de game_content)
PASTA_RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CAMINHO_LOGO = os.path.join(PASTA_RAIZ, "imagens", "logo.png")
CAMINHO_MAPA = os.path.join(PASTA_RAIZ, "imagens", "mapa_bar.png")

# Quao borrado e escuro fica o fundo
INTENSIDADE_BLUR = 8      # maior = mais borrado
INTENSIDADE_ESCURO = 110  # de 0 (nada) a 255 (preto total)


def carregar_imagem(caminho, tamanho=None):
    """Carrega uma imagem. Devolve None se o arquivo nao existir."""
    try:
        imagem = pygame.image.load(caminho).convert_alpha()
    except (pygame.error, FileNotFoundError):
        return None
    if tamanho:
        imagem = pygame.transform.smoothscale(imagem, tamanho)
    return imagem


def carregar_logo(escala=2):
    """
    Carrega o logo, corta a margem transparente (para ele ficar centralizado)
    e amplia sem borrar, porque e pixel art. Devolve None se o arquivo nao existir.
    """
    logo = carregar_imagem(CAMINHO_LOGO)
    if logo is None:
        return None
    logo = logo.subsurface(logo.get_bounding_rect()).copy()
    largura, altura = logo.get_size()
    return pygame.transform.scale(logo, (largura * escala, altura * escala))


def desfocar(superficie, intensidade=INTENSIDADE_BLUR):
    """Devolve uma versao desfocada (blur) da imagem, encolhendo e esticando ela."""
    largura, altura = superficie.get_size()
    pequena = pygame.transform.smoothscale(
        superficie.convert(),
        (max(1, largura // intensidade), max(1, altura // intensidade)),
    )
    return pygame.transform.smoothscale(pequena, (largura, altura))


def escurecer(superficie, intensidade=INTENSIDADE_ESCURO):
    """Devolve uma copia da imagem com um veu preto por cima."""
    resultado = superficie.copy()
    veu = pygame.Surface(resultado.get_size())
    veu.fill(PRETO)
    veu.set_alpha(intensidade)
    resultado.blit(veu, (0, 0))
    return resultado


def fundo_do_mapa(tamanho):
    """O mapa do jogo, desfocado e escurecido. Devolve None se a imagem nao existir."""
    mapa = carregar_imagem(CAMINHO_MAPA, tamanho)
    if mapa is None:
        return None
    return escurecer(desfocar(mapa))


def fundo_do_jogo(tela):
    """A tela do jogo neste instante (congelada), desfocada e escurecida."""
    return escurecer(desfocar(tela.copy()))


def desenhar_texto(tela, texto, fonte, cor, centro):
    """Desenha um texto centralizado na posicao indicada e devolve seu retangulo."""
    superficie = fonte.render(texto, True, cor)
    retangulo = superficie.get_rect(center=centro)
    tela.blit(superficie, retangulo)
    return retangulo


def rodar_menu(tela, relogio, titulo, opcoes, logo=None, fundo=None,
               subtitulo=None, cor_titulo=DOURADO, ao_esc=None):
    """
    Menu generico, usado pelo menu inicial, pela pausa e pelo game over.
    Devolve o texto da opcao escolhida (por exemplo "Jogar").

    logo:      imagem que aparece no lugar do titulo em texto
    fundo:     imagem de fundo do tamanho da tela (se None, fundo preto)
    subtitulo: texto menor abaixo do titulo (ex.: itens coletados)
    ao_esc:    texto da opcao devolvida se o jogador apertar ESC
    Se a janela for fechada, devolve a ultima opcao da lista.
    """
    largura, altura = tela.get_size()
    fonte_titulo = pygame.font.SysFont(FONTE_TITULO, int(altura * 0.125))
    fonte_sub = pygame.font.SysFont(FONTE_TEXTO, int(altura * 0.055))
    fonte_opcao = pygame.font.SysFont(FONTE_TEXTO, int(altura * 0.068))

    # Posicoes (tudo calculado em relacao ao tamanho da tela)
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
                #tocar efeito de click ao passar o mouse por cima da opcao selecionada
                pygame.mixer.Sound(efeito_click).play()
                if evento.key in (pygame.K_UP, pygame.K_w):
                    selecionada = (selecionada - 1) % len(opcoes)
                elif evento.key in (pygame.K_DOWN, pygame.K_s):
                    selecionada = (selecionada + 1) % len(opcoes)
                elif evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                    return opcoes[selecionada]
                elif evento.key == pygame.K_ESCAPE and ao_esc:
                    return ao_esc

            # Mouse: passar por cima seleciona, clicar confirma
            if evento.type == pygame.MOUSEMOTION:
                for i, ret in enumerate(retangulos):
                    if ret.collidepoint(evento.pos):
                        selecionada = i
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                for i, ret in enumerate(retangulos):
                    if ret.collidepoint(evento.pos):
                        return opcoes[i]

        # Desenho
        if fundo:
            tela.blit(fundo, (0, 0))
        else:
            tela.fill(PRETO)

        if logo:
            tela.blit(logo, logo.get_rect(midtop=(largura // 2, y_logo)))
        else:
            desenhar_texto(tela, titulo, fonte_titulo, cor_titulo,
                           (largura // 2, int(altura * 0.22)))

        if subtitulo:
            desenhar_texto(tela, subtitulo, fonte_sub, CREME,
                           (largura // 2, int(altura * 0.34)))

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
    """Mostra os controles. Qualquer tecla ou clique volta ao menu. Devolve "sair" se fecharem a janela."""
    largura, altura = tela.get_size()
    fonte_titulo = pygame.font.SysFont(FONTE_TITULO, int(altura * 0.09))
    fonte_texto = pygame.font.SysFont(FONTE_TEXTO, int(altura * 0.05))

    linhas = [
        "Setas ou WASD: mover o personagem",
        "Fuja dos inimigos: você tem 3 vidas",
        "Cerveja: 3 doses deixam você bêbado (controles invertidos)",
        "Energético: velocidade extra por 5 segundos",
        "Espetinho: tira a bebedeira e recupera 1 vida",
        "ESC: pausar o jogo",
    ]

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
        for i, linha in enumerate(linhas):
            desenhar_texto(tela, linha, fonte_texto, CREME,
                           (largura // 2, int(altura * 0.30) + i * int(altura * 0.085)))
        desenhar_texto(tela, "Pressione qualquer tecla para voltar", fonte_texto,
                       CINZA, (largura // 2, int(altura * 0.92)))

        pygame.display.flip()
        relogio.tick(60)


def menu_principal(tela, relogio):
    """Menu inicial. Devolve "jogar" ou "sair"."""
    logo = carregar_logo()                         # logo recortado e ampliado 2x
    fundo = fundo_do_mapa(tela.get_size())         # mapa desfocado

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


def menu_pausa(tela, relogio):
    """
    Menu de pausa (chamado quando o jogador aperta ESC durante o jogo).
    Mostra o jogo congelado, desfocado e escurecido ao fundo.
    Devolve "continuar", "reiniciar", "menu" ou "sair".
    """
    escolha = rodar_menu(tela, relogio, "PAUSADO",
                         ["Continuar", "Reiniciar", "Menu principal", "Sair"],
                         fundo=fundo_do_jogo(tela), ao_esc="Continuar")
    return {
        "Continuar": "continuar",
        "Reiniciar": "reiniciar",
        "Menu principal": "menu",
        "Sair": "sair",
    }[escolha]


def tela_game_over(tela, relogio, pontos=None):
    pygame.mixer.Sound(efeito_gameover).play()
    """
    Tela de game over. Devolve "reiniciar", "menu" ou "sair".
    pontos: quantidade de itens coletados (aparece abaixo do titulo).
    """
    subtitulo = f"Itens coletados: {pontos}" if pontos is not None else None

    escolha = rodar_menu(tela, relogio, "GAME OVER",
                         ["Jogar de novo", "Menu principal", "Sair"],
                         fundo=fundo_do_jogo(tela), subtitulo=subtitulo,
                         cor_titulo=VERMELHO)
    return {
        "Jogar de novo": "reiniciar",
        "Menu principal": "menu",
        "Sair": "sair",
    }[escolha]


# Teste do menu sozinho: python game_content/menu.py
if __name__ == "__main__":
    pygame.init()
    tela = pygame.display.set_mode((1366, 768))
    pygame.display.set_caption("OverChopp - Menu")
    relogio = pygame.time.Clock()

    print("Menu principal:", menu_principal(tela, relogio))
    print("Pausa:", menu_pausa(tela, relogio))
    print("Game over:", tela_game_over(tela, relogio, pontos=12))

    pygame.quit()
