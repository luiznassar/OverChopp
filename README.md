# OverChopp

Projeto final da disciplina de **Introdução à Programação** (2026.2), desenvolvido em Python com Pygame.

**OverChopp** é um jogo 2D de ação e sobrevivência ambientado em um bar. O jogador controla um cliente baderneiro que precisa coletar três tipos de itens espalhados pelo salão (**Cerveja**, **Energético** e **Espetinho**) enquanto foge de três seguranças que perseguem o personagem pelos corredores do estabelecimento. O sistema contabiliza em tempo real a quantidade coletada de cada item, as vidas restantes e o tempo sobrevivido, aumentando a velocidade dos inimigos a cada minuto de partida.

---

## Equipe e Divisão de Tarefas

| Foto | Integrante | Responsabilidade Principal | GitHub |
| :---: | :--- | :--- | :---: |
| <img src="https://github.com/Dinnax2.png" width="75"> | **Danilo** | Movimentação, animações direcionais e estados de efeito do personagem | "https://github.com/Dinnax2" |
| <img src="https://github.com/Giovanni-cin.png" width="75"> | **Giovanni** | Menu principal, tela de instruções, menu de pausa e game over | "https://github.com/Giovanni-cin" |
| <img src="https://github.com/luanaallatta4.png" width="75"> | **Luana** | Sistema de vidas, invencibilidade temporária e HUD de corações | "https://github.com/luanaallatta4" |
| <img src="https://github.com/lucadamotta11.png" width="75"> | **Lucas** | Construção da matriz do cenário, renderização do mapa e colisão com paredes | "https://github.com/lucadamotta11" |
| <img src="https://github.com/luiznassar.png" width="75"> | **Luiz** | Movimentação dos inimigos | "https://github.com/luiznassar" |
| <img src="https://github.com/nyck04.png" width="75"> | **Nycolas** | Sistema de coletáveis, probabilidades de surgimento de itens, efeitos dos itens e textos flutuantes | "https://github.com/nyck04" |
---

## Como Executar o Projeto

### 1. Pré-requisitos
Antes de executar o jogo, certifique-se de ter instalado em sua máquina:
* **Python 3** (versão 3.10 ou superior)
* **Git** (opcional, caso queira clonar o repositório pelo terminal)

### 2. Instalação
1. Clone este repositório para o seu computador (ou baixe o código em `.zip` e extraia):
   ```bash
   git clone https://github.com/luiznassar/OverChopp.git
   cd OverChopp
   ```

2. Instale a biblioteca **Pygame** necessária para rodar o jogo:
   ```bash
   pip install pygame
   ```

### 3. Execução
Com o terminal aberto **na pasta raiz do projeto** (`OverChopp/`), execute o arquivo principal:
```bash
python main.py
```
> **Observação:** Em sistemas Linux ou macOS, caso o comando `python` não seja reconhecido, utilize `python3 main.py`. É importante executar o comando a partir da pasta raiz para que o jogo localize corretamente os arquivos das pastas `imagens/`, `game_content/` e `soundtrack/`.

### 4. Controles
| Tecla / Ação | Função |
| :--- | :--- |
| `W` `A` `S` `D` ou `Setas` | Movimenta o personagem pelo bar e alterna entre as opções nos menus |
| `ESC` | Pausa a partida e abre o menu de pausa |
| `Enter` / `Espaço` | Confirma opções nos menus |

---