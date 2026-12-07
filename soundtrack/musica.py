import pygame
musica_fundo = "soundtrack/trilha_sonora_jogo.wav"
musica_slomo = "soundtrack/musica_bebado.wav"
efeito_click = "soundtrack/click.mp3"
efeito_drink = "soundtrack/drink.wav"
efeito_comer = "soundtrack/comer.wav"
efeito_gameover = "soundtrack/game_over.wav" 
grunhido1 = "soundtrack/grunhido1.wav"
grunhido2 = "soundtrack/grunhido2.wav"
grunhido3 = "soundtrack/grunhido3.wav"
grunhido4 = "soundtrack/grunhido4.wav"
vidro = "soundtrack/vidro_quebrando.wav"
restaurante = "soundtrack/restaurante.mp3"
class MusicaDupla:
    def __init__(self, caminho_normal, caminho_lenta, volume=0.5, velocidade_fade=2.0):
        # reserva 2 canais pra musica
        pygame.mixer.set_num_channels(16)
        pygame.mixer.set_reserved(2)

        self.sons = {
            "normal": pygame.mixer.Sound(caminho_normal),
            "lenta": pygame.mixer.Sound(caminho_lenta),
        }
        self.canais = {
            "normal": pygame.mixer.Channel(0),
            "lenta": pygame.mixer.Channel(1),
        }

        self.volume = volume
        self.velocidade_fade = velocidade_fade  # 2.0 = fade de ~0.5 s
        self.atual = "normal"

        #volume atual de cada canal 
        self.nivel = {"normal": 1.0, "lenta": 0.0}

        #as duas comecam em loop
        for nome in self.sons:
            self.canais[nome].play(self.sons[nome], loops=-1)
        self._aplicar_volume()

    def trocar(self, versao):
        self.atual = versao

    def update(self, dt):
        #dt em segundos
        passo = self.velocidade_fade * dt
        for nome in self.nivel:
            alvo = 1.0 if nome == self.atual else 0.0
            if self.nivel[nome] < alvo:
                self.nivel[nome] = min(alvo, self.nivel[nome] + passo)
            elif self.nivel[nome] > alvo:
                self.nivel[nome] = max(alvo, self.nivel[nome] - passo)
        self._aplicar_volume()

    def _aplicar_volume(self):
        for nome, canal in self.canais.items():
            canal.set_volume(self.nivel[nome] * self.volume)