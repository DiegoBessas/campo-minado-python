# Campo Minado (Python)

Implementação em Python do clássico jogo **Campo Minado**, jogado via terminal, com tabuleiro gerado aleatoriamente, revelação recursiva de células vazias (*flood fill*) e um placar de líderes persistente em arquivo.

Este projeto foi desenvolvido como o **Trabalho Final** da disciplina de **Algoritmos e Estruturas de Dados I**, no 1º período do curso de Engenharia de Software da **Faculdade de Nova Serrana (FANS)**, 1º semestre de 2025. A implementação e a apresentação foram feitas individualmente por Diego.

## Sobre o trabalho

O enunciado do trabalho (disponível em [`documentacao/enunciado-trabalho-final.pdf`](https://github.com/DiegoBessas/campo-minado-python/blob/main/campo-minado-python/documentacao/enunciado-trabalho-final.pdf) pedia um programa com aplicação no mundo real, atendendo no mínimo aos seguintes requisitos:

- Armazenamento de dados em arquivo
- Uso de 1 ou mais estruturas de dados compostas (listas, dicionários, sets etc.)
- Uso de 1 ou mais módulos próprios
- 5 ou mais funções
- Permitir cadastrar, pesquisar e interagir com os dados cadastrados
- Apresentação (PowerPoint) explicando a implementação, os desafios encontrados, e execução do código ao vivo

O projeto atende a todos os requisitos: os dados de pontuação são persistidos em `placar.json`; a estrutura do tabuleiro é uma lista de listas (matriz) e o placar é uma lista de dicionários; a lógica é dividida em 3 módulos (`tabuleiro_campo_minado`, `placar` e `jogo_campo_minado`); e, somadas, as funções dos três módulos ultrapassam bastante o mínimo de 5. Cadastrar/pesquisar/interagir com dados é atendido pelo próprio fluxo do jogo: cada partida finalizada é "cadastrada" no placar, e o jogador pode "pesquisar" (consultar) o placar de líderes a qualquer momento pelo menu.

## Como jogar

```bash
python3 jogo_campo_minado.py
```

O jogo é inteiramente por terminal, através de um menu:

```
1 - Novo Jogo
2 - Ver Placar
3 - Sair
```

Ao escolher "Novo Jogo", é preciso escolher a dificuldade:

| Dificuldade | Tabuleiro | Minas |
|---|---|---|
| Fácil | 8×8 | 10 |
| Médio | 12×12 | 25 |
| Difícil | 16×16 | 40 |

Durante a partida, as jogadas são feitas digitando a linha e a coluna separadas por espaço (ex.: `3 5`), ou `s` para desistir e sair da partida (contabilizada como derrota). Ao final de cada partida (vitória, derrota ou desistência), o jogador informa seu nome e a pontuação é registrada automaticamente no placar de líderes.

## Arquitetura — 3 módulos

O projeto segue uma separação clara de responsabilidades entre três módulos, cada um com uma única função dentro da aplicação:

### `tabuleiro_campo_minado.py` — Lógica do tabuleiro

O "motor" do jogo: não sabe nada sobre placar, tempo ou interação com o jogador. Responsável apenas por criar e manipular o estado do tabuleiro.

- `criar_tabuleiro(linhas, colunas, num_minas)` — gera a matriz do jogo, posicionando as minas aleatoriamente e calculando os números de dica ao redor de cada uma.
- `revelar_celula(...)` — revela uma célula e, se ela for vazia, propaga a revelação recursivamente para as 8 células vizinhas (*flood fill*) — o algoritmo responsável pelo efeito de "abrir uma área inteira" característico do Campo Minado.
- `verificar_vitoria(...)` — verifica se todas as células seguras já foram reveladas (vitória ocorre quando só restam células escondidas equivalentes ao número de minas).
- `imprimir_tabuleiro(...)` — formata e exibe o tabuleiro no terminal, com coordenadas numeradas.

### `placar.py` — Gerenciamento de pontuação

Isola toda a persistência de dados: o restante do programa não precisa saber como as pontuações são salvas.

- `carregar_placar()` / `salvar_placar(...)` — leitura e escrita do arquivo `placar.json`, com tratamento de erro para arquivo ausente ou corrompido.
- `calcular_pontuacao(...)` — regra de negócio da pontuação: vitórias rendem uma pontuação base de 2000 pontos, com bônus proporcional ao tamanho do tabuleiro e penalidade por tempo gasto (mínimo garantido de 100 pontos); derrotas rendem 20 pontos por célula segura revelada antes do fim da partida.
- `adicionar_pontuacao(...)` — valida os dados de uma partida, calcula a pontuação e adiciona ao placar.
- `exibir_placar()` — mostra os 10 melhores resultados em uma tabela formatada no terminal.

### `jogo_campo_minado.py` — Módulo principal

O "maestro" da aplicação: exibe o menu, captura as jogadas do usuário, controla o loop da partida e coordena os outros dois módulos.

## Estrutura do repositório

```
campo-minado-python/
├── README.md
├── .gitignore
├── jogo_campo_minado.py          → ponto de entrada (execute este arquivo)
├── tabuleiro_campo_minado.py
├── placar.py
├── primeira-versao/              → versão inicial do projeto, mantida para referência histórica
│   ├── jogo_campo_minado_v1.py
│   ├── tabuleiro_campo_minado_v1.py
│   └── placar_v1.py
└── documentacao/
    ├── enunciado-trabalho-final.pdf
    ├── ROTEIRO DO CAMPO MINADO.docx
    └── AEDS - TRABALHO FINAL.pptx  → apresentação usada na entrega do trabalho
```

### Sobre as duas versões

O projeto passou por uma segunda iteração antes da entrega final. A pasta [`primeira-versao`](https://github.com/DiegoBessas/campo-minado-python/tree/main/campo-minado-python/primeira-versao) preserva a versão inicial, funcionalmente muito próxima da versão final — a diferença está sobretudo na qualidade da documentação interna (docstrings explicando cada função e sua conexão com os requisitos do trabalho) e em pequenos refinamentos de código (ex.: `verificar_vitoria` usando `linha.count('-')` em vez de um laço manual). Os arquivos na raiz do repositório representam a **versão final**, entregue e apresentada.

> Nota de curiosidade: entre os arquivos de material bruto do trabalho havia indícios (um arquivo de bloqueio temporário do Word) de que a ideia original avaliada para o projeto foi um jogo de xadrez, antes da decisão final pelo Campo Minado.

## Requisitos

```bash
python3 --version  # Python 3.x — não requer bibliotecas externas
```

O projeto usa apenas módulos da biblioteca padrão do Python (`random`, `json`, `os`, `time`).

## Referência

Trabalho Final da disciplina de Algoritmos e Estruturas de Dados I, Prof. Bruno Fernando Lacerda de Oliveira, FANS — 1º semestre de 2025.
