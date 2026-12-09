<div align="center">

## OverChopp

<img src="imagens/logo.png" width="400" alt="Logo do OverChopp">

**Colete. Fuja. Sobreviva.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-228B22?style=for-the-badge)
![UFPE](https://img.shields.io/badge/UFPE-CIn-B22222?style=for-the-badge)
![Semestre](https://img.shields.io/badge/Semestre-2026.2-D4A017?style=for-the-badge)

</div>

Projeto final da disciplina de **Introdução à Programação** (2026.2), desenvolvido em Python com Pygame.

**OverChopp** é um jogo 2D de ação e sobrevivência ambientado em um bar. O jogador controla um cliente baderneiro que precisa coletar três tipos de itens espalhados pelo salão (**Cerveja**, **Energético** e **Espetinho**) enquanto foge de três seguranças que perseguem o personagem pelos corredores do estabelecimento. O sistema contabiliza em tempo real a quantidade coletada de cada item, as vidas restantes e o tempo sobrevivido, aumentando a velocidade dos inimigos a cada minuto de partida.

---

## Galeria do Jogo

<div align="center">

### Menu Principal

<img src="imagens/menu.png" width="850" alt="Menu principal do OverChopp">

### Gameplay

<img src="imagens/jogo.png" width="850" alt="Partida do OverChopp">

### Game Over

<img src="imagens/gameover.png" width="850" alt="Tela de Game Over">

</div>

---

## 1. Equipe e Divisão de Tarefas


## 1. Equipe e Divisão de Tarefas

| Foto | Integrante | Responsabilidade Principal | GitHub |
| :---: | :--- | :--- | :---: |
| <img src="https://github.com/Dinnax2.png" width="75"> | **Danilo** | Movimentação do personagem, sprites direcionais e estados de efeito do personagem | [@Dinnax2](https://github.com/Dinnax2) |
| <img src="https://github.com/Giovanni-cin.png" width="75"> | **Giovanni** | Menu principal, tela de instruções, menu de pausa e game over | [@Giovanni-cin](https://github.com/Giovanni-cin) |
| <img src="https://github.com/luanaallatta4.png" width="75"> | **Luana** | Sistema de vidas, invencibilidade temporária e HUD de corações | [@luanaallatta4](https://github.com/luanaallatta4) |
| <img src="https://github.com/lucadamotta11.png" width="75"> | **Luca** | Construção da matriz do cenário, renderização do mapa e colisão com paredes | [@lucadamotta11](https://github.com/lucadamotta11) |
| <img src="https://github.com/luiznassar.png" width="75"> | **Luiz** | Desenvolvimento do algoritmo de perseguição dos inimigos, sprites direcionais e sistema de dificuldade progressiva. | [@luiznassar](https://github.com/luiznassar) |
| <img src="https://github.com/nyck04.png" width="75"> | **Nycolas** | Sistema de coletáveis, probabilidades de surgimento de itens, efeitos dos itens e textos flutuantes | [@nyck04](https://github.com/nyck04) |

---


## 2. Como Executar o Projeto

### 2.1. Pré-requisitos
Antes de executar o jogo, certifique-se de ter instalado em sua máquina:
* **Python 3** (versão 3.10 ou superior)
* **Git** (opcional, caso queira clonar o repositório pelo terminal)

### 2.2. Instalação
1. Clone este repositório para o seu computador (ou baixe o código em `.zip` e extraia):
   ```bash
   git clone https://github.com/luiznassar/OverChopp.git
   cd OverChopp
   ```

2. Instale a biblioteca **Pygame** necessária para rodar o jogo:
   ```bash
   pip install pygame
   ```

### 2.3. Execução
Com o terminal aberto **na pasta raiz do projeto** (`OverChopp/`), execute o arquivo principal:
```bash
python main.py
```
> **Observação:** Em sistemas Linux ou macOS, caso o comando `python` não seja reconhecido, utilize `python3 main.py`. É importante executar o comando a partir da pasta raiz para que o jogo localize corretamente os arquivos das pastas `imagens/`, `game_content/` e `soundtrack/`.

### 2.4. Controles
| Tecla / Ação | Função |
| :--- | :--- |
| `W` `A` `S` `D` ou `Setas` | Movimenta o personagem pelo bar e alterna entre as opções nos menus |
| `ESC` | Pausa a partida e abre o menu de pausa |
| `Enter` / `Espaço` | Confirma opções nos menus |


## 3. Funcionalidades do Jogo

O OverChopp conta com diversas mecânicas que tornam cada partida dinâmica e desafiadora.

- Sistema de perseguição com três seguranças.
- Dificuldade progressiva ao longo da partida.
- Sistema de três vidas.
- Invencibilidade temporária após perder uma vida.
- Geração de coletáveis com diferentes probabilidades.
- Efeitos temporários de velocidade e embriaguez.
- Sistema de colisão com paredes e obstáculos.
- Contadores de itens coletados e tempo de sobrevivência.
- Sprites direcionais para o jogador e os inimigos.
- Trilha sonora e efeitos sonoros personalizados.
- Menus de início, instruções, pausa e game over.

---

## 4. Coletáveis

Cada coletável possui características próprias que influenciam diretamente a estratégia do jogador.

| Sprite | Item | Efeito |
| :---: | :---: | :--- |
| <img src="imagens/coletavel-cerveja.png" width="50"> | **Cerveja** | Efeito de embriaguez |
| <img src="imagens/coletavel-energetico.png" width="50"> | **Energético** | Aumento temporário de velocidade |
| <img src="imagens/coletavel-espetinho.png" width="50"> | **Espetinho** | Recuperação de uma vida |


---

## 5. Sistema de Inimigos

Os três seguranças perseguem o jogador utilizando a matriz do cenário como referência para sua movimentação.

O sistema de inimigos contempla:

- Navegação pelo cenário.
- Perseguição do personagem.
- Sprites direcionais de acordo com a movimentação.
- Respeito aos limites e obstáculos do mapa.
- Aumento progressivo da velocidade a cada minuto de partida.

Dessa forma, quanto maior o tempo de sobrevivência, maior será a dificuldade do jogo.

---

## 6. Tecnologias Utilizadas

<div align="center">

<img src="https://skillicons.dev/icons?i=python,git,github,vscode" />

<br>

<img src="https://img.shields.io/badge/Pygame-Game%20Development-228B22?style=for-the-badge">

</div>

| Tecnologia | Aplicação |
| :--- | :--- |
| **Python** | Linguagem principal do projeto. |
| **Pygame** | Renderização gráfica, eventos, movimentação e áudio. |
| **Git** | Controle de versões do código. |
| **GitHub** | Desenvolvimento colaborativo e hospedagem do projeto. |
| **Visual Studio Code** | Ambiente de desenvolvimento. |

---

## 7. Estrutura do Projeto

```text
OverChopp/
├── game_content/
│   ├── mapa.py
│   ├── menu.py
│   ├── movimentacao_inimigos.py
│   ├── movimentacao_personagem.py
│   └── sistema_de_vida.py
├── imagens/
├── soundtrack/
├── coletaveis.py
├── colisoes.py
├── constant.py
├── rodar_jogo.py
├── main.py
└── README.md
```

| Arquivo ou Pasta | Função |
| :--- | :--- |
| `main.py` | Inicialização e gerenciamento dos estados do jogo. |
| `rodar_jogo.py` | Loop principal da partida. |
| `constant.py` | Armazenamento das constantes do projeto. |
| `coletaveis.py` | Gerenciamento dos itens coletáveis. |
| `colisoes.py` | Tratamento das colisões. |
| `game_content/` | Implementação das principais mecânicas do jogo. |
| `imagens/` | Recursos gráficos, sprites e cenário. |
| `soundtrack/` | Trilhas sonoras e efeitos de áudio. |

---

## 8. Aprendizados

Durante o desenvolvimento do OverChopp, a equipe aplicou diversos conhecimentos adquiridos na disciplina de Introdução à Programação:

- Lógica de programação.
- Estruturas condicionais e de repetição.
- Funções e modularização.
- Listas e matrizes.
- Programação orientada a objetos.
- Algoritmos de movimentação e perseguição.
- Gerenciamento de eventos.
- Desenvolvimento de interfaces gráficas.
- Controle de versões e trabalho em equipe.

---

## 9. Contexto Acadêmico

| Informação | Descrição |
| :--- | :--- |
| Universidade | Universidade Federal de Pernambuco (UFPE) |
| Centro | Centro de Informática (CIn) |
| Curso | Engenharia da Computação |
| Disciplina | Introdução à Programação |
| Semestre | 2026.2 |

---

<div align="center">

## OVERCHOPP

**Colete. Fuja. Sobreviva.**

*O bar fecha. A perseguição não.*

Desenvolvido pela equipe OverChopp — CIn/UFPE, 2026.2.

</div>
