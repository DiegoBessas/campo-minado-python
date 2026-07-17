# tabuleiro_campo_minado.py
#
# MÓDULO DE LÓGICA DO TABULEIRO
#
# Responsabilidade:
# Este módulo contém a "engine" do jogo. Ele não sabe nada sobre placar, tempo ou
# interação com o jogador. Sua única responsabilidade é criar, manipular e
# verificar o estado do tabuleiro do Campo Minado. Essa separação torna o código
# mais testável e reutilizável.
#
# Requisitos do Trabalho Atendidos:
# - Uso de 1 ou mais módulos (este é o segundo módulo).
# - Estruturas de Dados Compostas (lista de listas, ou seja, uma matriz).
# - Implementação de 5 ou mais funções (este módulo tem 4 funções).

import random

def criar_tabuleiro(linhas, colunas, num_minas):
    """
    Cria um novo tabuleiro com minas e números de dicas.

    Parâmetros:
        linhas (int): Número de linhas do tabuleiro.
        colunas (int): Número de colunas do tabuleiro.
        num_minas (int): Quantidade de minas a serem posicionadas.

    Retorna:
        list[list[str]]: Uma matriz (lista de listas) que representa o tabuleiro
                         completo, com as minas ('M') e as dicas numéricas.

    Conexão com os Requisitos do Trabalho:
        - Estruturas de Dados: Utiliza intensivamente uma lista de listas para representar a matriz do jogo.
        - Algoritmos: Implementa um algoritmo para:
            1. Posicionar minas aleatoriamente.
            2. Calcular e posicionar os números de dicas ao redor das minas.
    """
    # 1. Inicializa o tabuleiro com zeros. Usar um valor numérico facilita
    #    a etapa de contagem de minas adjacentes.
    tabuleiro = [[0 for _ in range(colunas)] for _ in range(linhas)]

    # 2. Posiciona as minas aleatoriamente.
    minas_plantadas = 0
    while minas_plantadas < num_minas:
        l, c = random.randint(0, linhas - 1), random.randint(0, colunas - 1)
        # Garante que uma mina não seja plantada onde já existe outra.
        if tabuleiro[l][c] != 'M':
            tabuleiro[l][c] = 'M'
            minas_plantadas += 1
            # 3. Incrementa o contador de minas nas células vizinhas.
            # Este laço aninhado percorre um quadrado 3x3 ao redor da mina.
            for x in range(-1, 2):
                for y in range(-1, 2):
                    vizinho_l, vizinho_c = l + x, c + y
                    # Verifica se a célula vizinha está dentro dos limites do tabuleiro.
                    if 0 <= vizinho_l < linhas and 0 <= vizinho_c < colunas:
                        # Incrementa apenas se a célula vizinha não for, ela mesma, uma mina.
                        if tabuleiro[vizinho_l][vizinho_c] != 'M':
                            tabuleiro[vizinho_l][vizinho_c] += 1

    # 4. Converte os números para string para a exibição final.
    #    Onde o valor for 0, substitui por um espaço ' ' para um visual mais limpo.
    for i in range(linhas):
        for j in range(colunas):
            if isinstance(tabuleiro[i][j], int):
                tabuleiro[i][j] = str(tabuleiro[i][j]) if tabuleiro[i][j] > 0 else ' '
    return tabuleiro

def revelar_celula(tabuleiro_real, tabuleiro_visivel, linha, coluna, tamanho, num_minas_total):
    """
    Revela uma célula e, se for vazia, revela recursivamente suas vizinhas.

    Parâmetros:
        tabuleiro_real (list[list[str]]): A matriz com a solução do jogo.
        tabuleiro_visivel (list[list[str]]): A matriz que o jogador vê.
        linha (int), coluna (int): Coordenadas da jogada.
        tamanho (int): Dimensão do tabuleiro.
        num_minas_total (int): Total de minas.

    Retorna:
        bool: True se o jogador acertou uma mina (fim de jogo), False caso contrário.

    Conexão com os Requisitos do Trabalho:
        - Algoritmos: Implementa um algoritmo de recursão (flood fill ou preenchimento)
          que é um conceito fundamental em ciência da computação.
        - Interação com Dados: Modifica a estrutura de dados (tabuleiro_visivel) com base na lógica do jogo.
    """
    # Condições de parada da recursão (casos base):
    # 1. A jogada está fora do tabuleiro.
    if not (0 <= linha < tamanho and 0 <= coluna < tamanho):
        return False
    # 2. A célula já foi revelada.
    if tabuleiro_visivel[linha][coluna] != '-':
        return False

    # Verifica o conteúdo da célula no tabuleiro real (com as respostas).
    valor_real = tabuleiro_real[linha][coluna]

    # 3. A célula contém uma mina - o jogo acaba.
    if valor_real == 'M':
        tabuleiro_visivel[linha][coluna] = '*'  # Marca a mina estourada no tabuleiro visível.
        return True  # Sinaliza que o jogo foi perdido.

    # Se a célula é segura, revela seu conteúdo no tabuleiro visível.
    tabuleiro_visivel[linha][coluna] = valor_real

    # Caso recursivo: se a célula revelada for vazia (' '), chama a função
    # para todos os seus 8 vizinhos, propagando a revelação.
    if valor_real == ' ':
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue  # Não chama recursivamente para a própria célula.
                revelar_celula(tabuleiro_real, tabuleiro_visivel, linha + dr, coluna + dc, tamanho, num_minas_total)

    return False # Sinaliza que a jogada foi segura.

def verificar_vitoria(tabuleiro_visivel, tamanho, num_minas):
    """
    Verifica se a condição de vitória foi atingida.

    Parâmetros:
        tabuleiro_visivel (list[list[str]]): A matriz que o jogador vê.
        tamanho (int): Dimensão do tabuleiro.
        num_minas (int): Número total de minas.

    Retorna:
        bool: True se o jogador venceu, False caso contrário.

    O que faz?
        A vitória ocorre quando o número de células ainda não reveladas ('-')
        é exatamente igual ao número total de minas. Isso significa que todas as
        células seguras já foram abertas.
    """
    celulas_escondidas = 0
    for linha in tabuleiro_visivel:
        celulas_escondidas += linha.count('-')
    return celulas_escondidas == num_minas

def imprimir_tabuleiro(tabuleiro, tamanho=None):
    """
    Imprime uma representação visual do tabuleiro no console.

    Parâmetros:
        tabuleiro (list[list[str]]): A matriz a ser impressa.
        tamanho (int, opcional): Dimensão do tabuleiro.

    O que faz?
        Formata a matriz para uma exibição amigável, com coordenadas
        numéricas nas bordas para facilitar as jogadas do usuário.
    """
    if tamanho is None:
        tamanho = len(tabuleiro)
    # Imprime o cabeçalho das colunas (0 1 2 3 ...)
    print("   " + " ".join(map(str, range(tamanho))))
    # Imprime cada linha, precedida pelo seu índice.
    for idx, linha in enumerate(tabuleiro):
        # f"{idx:2}" formata o número da linha para ocupar 2 espaços, alinhando tabuleiros > 10.
        print(f"{idx:2} " + " ".join(linha))