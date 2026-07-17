import random

def criar_tabuleiro(linhas, colunas, num_minas):
    # Cria uma matriz representando o tabuleiro, preenchida inicialmente com zeros
    tabuleiro = [[0 for _ in range(colunas)] for _ in range(linhas)]
    minas = 0
    # Posiciona as minas aleatoriamente no tabuleiro
    while minas < num_minas:
        l = random.randint(0, linhas - 1)
        c = random.randint(0, colunas - 1)
        if tabuleiro[l][c] != 'M':
            tabuleiro[l][c] = 'M'
            minas += 1
            # Incrementa o contador de minas nos vizinhos
            for x in range(-1, 2):
                for y in range(-1, 2):
                    ni, nj = l + x, c + y
                    if 0 <= ni < linhas and 0 <= nj < colunas:
                        if tabuleiro[ni][nj] != 'M':
                            tabuleiro[ni][nj] += 1
    # Converte os números para string e mantém espaços onde não há minas vizinhas
    for i in range(linhas):
        for j in range(colunas):
            if tabuleiro[i][j] == 'M':
                continue
            tabuleiro[i][j] = str(tabuleiro[i][j]) if tabuleiro[i][j] > 0 else ' '
    return tabuleiro

# Função para revelar uma célula no tabuleiro visível
def revelar_celula(tabuleiro_real, tabuleiro_visivel, linha, coluna, tamanho, num_minas_total):
    """
    Revela uma célula no tabuleiro visível.
    Retorna True se uma mina for atingida, False caso contrário.
    """
    if not (0 <= linha < tamanho and 0 <= coluna < tamanho):
        return False # Coordenadas inválidas
    
    if tabuleiro_visivel[linha][coluna] != '-':
        # Já revelada ou marcada, ou fora dos limites em chamada recursiva
        return False 

    if tabuleiro_real[linha][coluna] == 'M' or tabuleiro_real[linha][coluna] == '*':
        tabuleiro_visivel[linha][coluna] = '*' # Revela a mina no tabuleiro visível
        return True # Acertou uma mina
    
    # Se não é mina, revela a célula
    tabuleiro_visivel[linha][coluna] = tabuleiro_real[linha][coluna]
    
    # Lógica de revelação recursiva para células com 0 minas adjacentes
    if tabuleiro_real[linha][coluna] == ' ' or tabuleiro_real[linha][coluna] == 0:
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nova_linha, nova_coluna = linha + dr, coluna + dc
                if 0 <= nova_linha < tamanho and 0 <= nova_coluna < tamanho and tabuleiro_visivel[nova_linha][nova_coluna] == '-':
                    revelar_celula(tabuleiro_real, tabuleiro_visivel, nova_linha, nova_coluna, tamanho, num_minas_total)
    
    return False # Célula segura revelada

def verificar_vitoria(tabuleiro_visivel, tamanho, num_minas):
    """Verifica se o jogador venceu (todas as células não minadas foram reveladas)."""
    celulas_escondidas_e_minas = 0
    for r in range(tamanho):
        for c in range(tamanho):
            if tabuleiro_visivel[r][c] == '-': # Célula ainda escondida
                celulas_escondidas_e_minas += 1
    # Se o número de células escondidas for igual ao número de minas,
    # significa que todas as células não minadas foram reveladas.
    return celulas_escondidas_e_minas == num_minas

def imprimir_tabuleiro(tabuleiro, tamanho=None):
    """Imprime o tabuleiro de forma amigável para o usuário."""
    if tamanho is None:
        tamanho = len(tabuleiro)
    print("   " + " ".join([str(i) for i in range(tamanho)]))
    for idx, linha in enumerate(tabuleiro):
        print(f"{idx:2} " + " ".join(linha))