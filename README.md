<div align="center">

## OverChopp

<img src="imagens/logo_recortada.png" width="400" alt="Logo do OverChopp">

**A conta chegou, e os seguranças também.**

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

| Foto | Integrante | Responsabilidade Principal | GitHub |
| :---: | :--- | :--- | :---: |
| <img src="https://github.com/Dinnax2.png" width="75"> | **Danilo Freitas da Silva** | Movimentação do personagem, sprites direcionais e estados de efeito do personagem. | [@Dinnax2](https://github.com/Dinnax2) |
| <img src="https://github.com/Giovanni-cin.png" width="75"> | **José Giovanni Nogueira da Silva** | Menu principal, tela de instruções, menu de pausa e game over. | [@Giovanni-cin](https://github.com/Giovanni-cin) |
| <img src="https://github.com/luanaallatta4.png" width="75"> | **Luana Allatta Guerra** | Sistema de vidas, invencibilidade temporária e HUD de corações. | [@luanaallatta4](https://github.com/luanaallatta4) |
| <img src="https://github.com/lucadamotta11.png" width="75"> | **Luca da Mutta Campos Lopes Nunes** | Construção da matriz do cenário, renderização do mapa e colisão com paredes. | [@lucadamotta11](https://github.com/lucadamotta11) |
| <img src="https://github.com/luiznassar.png" width="75"> | **Luiz Gabriel Nassar Pessoa de Mello** | Desenvolvimento do algoritmo de perseguição dos inimigos, sprites direcionais e sistema de dificuldade progressiva. | [@luiznassar](https://github.com/luiznassar) |
| <img src="https://github.com/nyck04.png" width="75"> | **Nycolas Henrique Moraes de Souza** | Sistema de coletáveis, probabilidades de surgimento de itens, efeitos dos itens e textos flutuantes. | [@nyck04](https://github.com/nyck04) |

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
| `W` `A` `S` `D` ou `Setas` | Movimenta o personagem pelo bar e alterna entre as opções nos menus. |
| `ESC` | Pausa a partida e abre o menu de pausa. |
| `Enter` / `Espaço` | Confirma opções nos menus. |


## 3. Funcionalidades do Jogo

O OverChopp conta com diversas mecânicas que tornam cada partida interativa, dinâmica e desafiadora.

- Sistema de perseguição com três seguranças.
- Dificuldade progressiva ao longo da partida.
- Sistema de três vidas.
- Invencibilidade temporária após perder uma vida.
- Geração de coletáveis com diferentes probabilidades.
- Efeitos temporários de velocidade e embriaguez.
- Sistema de colisão com paredes e obstáculos.
- Contadores de itens coletados e tempo de sobrevivência.
- Trilha sonora e efeitos sonoros personalizados.
- Menus de início, instruções, pausa e game over.

---

## 4. Coletáveis

Cada coletável possui características próprias que influenciam diretamente a estratégia do jogador.

| Sprite | Item | Efeito |
| :---: | :---: | :--- |
| <img src="imagens/coletavel-cerveja.png" height="45"> | **Cerveja** | Ao coletar 3 cervejas, o personagem entra em estado de embriaguez por 2,5 segundos, tendo seus controles direcionais invertidos. Caso pegue outra cerveja enquanto o efeito ainda estiver ativo, a duração é renovada por mais 2,5 segundos. |
| <img src="imagens/coletavel-energetico.png" height="45"> | **Energético** | Aumento temporário de velocidade por 5 segundos. |
| <img src="imagens/coletavel-espetinho.png" height="45"> | **Espetinho** | Recuperação de uma vida. |


Sempre que o jogador coleta um item, outro surge imediatamente em uma posição livre aleatória do mapa. Para manter o equilíbrio do jogo, o espetinho tem menor chance de aparecer e fica limitado a, no máximo, uma unidade ativa por vez no cenário. 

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

## 6. Tecnologias e Bibliotecas Utilizadas

<div align="center">

<img src="https://skillicons.dev/icons?i=python,git,github,vscode" />

<br>

<img src="https://img.shields.io/badge/Pygame-Game%20Development-228B22?style=for-the-badge">

</div>

| Tecnologia / Biblioteca | Uso |
| :--- | :--- |
| **Python 3** | Linguagem obrigatória da disciplina, escolhida pela legibilidade e pelas estruturas nativas (listas, dicionários e tuplas) usadas na matriz do mapa e na busca de caminhos. |
| **Pygame** | Biblioteca escolhida para o desenvolvimento do jogo por oferecer controle de janela e taxa de quadros (`Clock`), detecção de colisões (`Rect.colliderect`), transparência de superfícies (`SRCALPHA`) e reprodução simultânea de trilha e efeitos sonoros (`mixer`). |
| **`os` (Biblioteca Padrão)** | Utilizada em `mapa.py` e `menu.py` (`os.path.join`) para garantir compatibilidade dos caminhos de arquivos entre diferentes sistemas operacionais (Windows e Linux). |
| **`random` (Biblioteca Padrão)** | Utilizada em `coletaveis.py` (`choices` e `choice`) para o sorteio ponderado e posicionamento aleatório dos itens, e em `sistema_de_vida.py` (`randint`) para variar os efeitos sonoros ao sofrer dano. |
| **Git e GitHub** | Utilizados para controle de versão, hospedagem do código e integração paralela das funcionalidades desenvolvidas por cada membro da equipe. |
| **Visual Studio Code** | Editor de código utilizado pela equipe para implementação, depuração e testes locais. |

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

## 8. Aplicação dos Conceitos da Disciplina

Durante o desenvolvimento do OverChopp, a equipe aplicou diversos conhecimentos adquiridos na disciplina de Introdução à Programação:

| Conceito | Onde e Como Foi Aplicado no Projeto |
| :--- | :--- |
| **Programação Orientada a Objetos** | Modelagem das entidades principais através de classes e objetos: `player` (`movimentacao_personagem.py`), `Inimigo` (`movimentacao_inimigos.py`), `SistemaVida` (`sistema_de_vida.py`), `TextoFlutuante` (`coletaveis.py`) e `MusicaDupla` (`soundtrack/musica.py`). |
| **Herança e Polimorfismo** | Em `coletaveis.py`, a classe base `Coletavel` define os métodos comuns (`desenhar` e `aplicar_efeito`), enquanto `Cerveja`, `Energetico` e `Espetinho` herdam dessa classe e sobrescrevem `aplicar_efeito(jogador)` com comportamentos distintos. |
| **Matrizes** | `MATRIZ_MAPA` em `game_content/mapa.py` (`33 x 59`) mapeia áreas livres (`0`) e obstáculos (`1`), servindo de base para a colisão do jogador (`colisoes.py`), navegação dos inimigos (`movimentacao_inimigos.py`) e sorteio de itens (`rodar_jogo.py`). |
| **Dicionários, Listas e Tuplas** | Dicionários gerenciam o placar de coleta (`jogador.coletados`), o cache de imagens (`Coletavel.imagens`), o grafo de posições válidas (`POSICOES_VALIDAS`) e o mapeamento de opções dos menus (`menu.py`). |
| **Laços e Condicionais** | Controlam o game loop a 60 FPS (`rodar_jogo.py`), a verificação de colisões ortogonais e diagonais (`colisoes.py`), os temporizadores de efeitos e a atualização frame a frame das entidades. |
| **Modularização e Funções** | Separação do código em módulos com funções específicas (`colisao_paredes`, `criar_item`, `coletar`, `buscar_caminho`, `rodar_menu`, `desenhar_placar`) e constantes centralizadas em `constant.py`. |

---

## 9. Erros, Desafios e Lições Aprendidas

### 9.1. Maior Erro e Como Lidamos
* **Erro:** Nas primeiras versões do sistema de colisão, o alinhamento entre a matriz lógica do cenário e as caixas de colisão (`Rect`) do personagem apresentava inconsistências. Em diferentes iterações, o jogador conseguia atravessar paredes, sair completamente dos limites da tela ou ficava impedido de acessar corredores livres do bar.
* **Como lidamos:** Refinamos a matriz do mapa (`MATRIZ_MAPA`) e ajustamos a hitbox do personagem e a verificação de colisões ortogonais e diagonais em `colisoes.py`, garantindo bloqueio esperado nas paredes sem travar a passagem pelos corredores. Ainda assim, pequenos pontos no mapa ainda se apresentam como becos sem saída, embora não interfiram fortemente na jogabilidade.

### 9.2. Maior Desafio e Como Lidamos
* **Desafio:** Equilibrar a velocidade base dos inimigos e a penalidade da embriaguez causada pela cerveja. Nos primeiros testes, a combinação de inimigos rápidos com controles invertidos tornava a fuga praticamente impossível, deixando impossível vencer logo nos primeiros minutos.
* **Como lidamos:** Realizamos testes ajustando as constantes em `constant.py`, calibrando a velocidade dos seguranças (`VEL_INIMIGO`). Posteriormente implementamos a mecânica de aceleração por minuto dos inimigos, permitindo uma maior sobrevivência no início do jogo sem deixar monótono com o passar do tempo. Também limitamos o surgimento do espetinho a uma unidade por vez no mapa para manter a recuperação de vida estratégica sem facilitar demais a partida.

### 9.3. Lições Aprendidas
* **Importância de testes iterativos de jogabilidade:** Mecânicas que parecem equilibradas no código (como a cura da embriaguez pelo espetinho ou a velocidade dos inimigos) só revelam falhas de balanceamento quando testadas na prática em partidas reais.
* **Centralização de parâmetros:** Concentrar termos constantes diretamente ligados à jogabilidade em um único arquivo (`constant.py`) facilita os ajustes de dificuldade sem precisar alterar a lógica principal do jogo.
* **Versionamento com Git:** Trabalhar em branches separadas por funcionalidade evitou conflitos diretos no código principal e organizou as entregas para os checkpoints da disciplina.
* **Construção progressiva do sistema:** Garantir primeiro os requisitos mínimos jogáveis permitiu refinar colisões, balanceamento e recursos visuais e sonoros com segurança nas etapas finais.

---

## 10. Contexto Acadêmico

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

**A conta chegou, e os seguranças também.**

Desenvolvido pela equipe OverChopp — CIn/UFPE, 2026.2.

</div>
