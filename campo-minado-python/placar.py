# placar.py
#
# MÓDULO DE GERENCIAMENTO DE PONTUAÇÃO
#
# Responsabilidade:
# Este módulo é inteiramente dedicado a gerenciar o placar de líderes do jogo.
# Ele lida com todas as operações de arquivo, como salvar e carregar as pontuações,
# garantindo que o resto do programa não precise se preocupar com os detalhes
# de como os dados são persistidos. Isso demonstra o princípio da separação de
# responsabilidades, um pilar da boa programação modular.
#
# Requisitos do Trabalho Atendidos:
# - Armazenamento de dados em arquivos (utilizando JSON).
# - Uso de 1 ou mais módulos (este é um módulo).
# - Uso de estruturas de dados compostas (lista de dicionários).
# - Implementação de 5 ou mais funções (este módulo contém 5 funções).

import json
import os

# Constante que define o nome do arquivo para persistência dos dados.
# Usar uma constante torna o código mais fácil de manter.
ARQUIVO_PLACAR = 'placar.json'

def carregar_placar():
    """
    Carrega o placar do arquivo JSON.

    O que faz?
        Verifica se o arquivo de placar existe e não está vazio. Se sim, lê o
        conteúdo do arquivo e o converte de uma string JSON para uma estrutura
        de dados do Python (uma lista de dicionários).

    Retorna:
        list: Uma lista de dicionários, onde cada dicionário representa uma
              entrada no placar. Ex: [{'nome': 'Ana', 'pontuacao': 500}, ...].
              Retorna uma lista vazia se o arquivo não existir, estiver vazio
              ou corrompido, garantindo que o programa principal sempre receba
              um tipo de dado consistente.

    Conexão com os Requisitos do Trabalho:
        - Interação com Arquivos: Demonstra a leitura de dados de um arquivo.
        - Estruturas de Dados: Converte os dados do arquivo para uma lista de dicionários.
        - Robustez: Utiliza 'try-except' para lidar com possíveis erros de
          formatação no JSON (arquivo corrompido), evitando que o programa quebre.
    """
    # Verifica a existência e o tamanho do arquivo para evitar erros.
    if not os.path.exists(ARQUIVO_PLACAR) or os.path.getsize(ARQUIVO_PLACAR) == 0:
        return []
    try:
        # 'with open' garante que o arquivo seja fechado corretamente, mesmo que ocorram erros.
        with open(ARQUIVO_PLACAR, 'r', encoding='utf-8') as f:
            # json.load() desserializa o JSON, transformando-o em um objeto Python.
            return json.load(f)
    except json.JSONDecodeError:
        # Tratamento de erro para o caso de o arquivo estar mal formatado.
        print(f"Aviso: O arquivo '{ARQUIVO_PLACAR}' está corrompido. Um novo placar será criado.")
        return []

def salvar_placar(placar_data):
    """
    Salva os dados do placar no arquivo JSON.

    Parâmetros:
        placar_data (list): A lista de dicionários contendo as pontuações atualizadas.

    O que faz?
        Recebe a lista de pontuações, ordena do maior para o menor e a escreve
        no arquivo JSON, formatando-a para ser legível por humanos.

    Conexão com os Requisitos do Trabalho:
        - Interação com Arquivos: Demonstra a escrita de dados em um arquivo.
        - Estruturas de Dados: Manipula uma lista de dicionários.
        - Funções e Algoritmos: Utiliza a função 'sort' com uma expressão 'lambda'
          para ordenar a estrutura de dados com base em um critério específico (a pontuação).
    """
    # Ordena o placar com base na chave 'pontuacao' de cada dicionário, em ordem decrescente.
    # A função lambda é uma pequena função anônima usada aqui como critério de ordenação.
    placar_data.sort(key=lambda x: x['pontuacao'], reverse=True)

    # Abre o arquivo em modo de escrita ('w').
    with open(ARQUIVO_PLACAR, 'w', encoding='utf-8') as f:
        # json.dump() serializa o objeto Python para uma string no formato JSON.
        # 'indent=4' formata o arquivo JSON de forma hierárquica e legível.
        # 'ensure_ascii=False' permite que caracteres acentuados (como em nomes) sejam salvos corretamente.
        json.dump(placar_data, f, indent=4, ensure_ascii=False)

def calcular_pontuacao(status, tempo, celulas_reveladas_seguras, tamanho, num_minas):
    """
    Calcula a pontuação final do jogador com base em seu desempenho.

    Parâmetros:
        status (str): 'Venceu' ou 'Perdeu'.
        tempo (int/float): Tempo da partida em segundos.
        celulas_reveladas_seguras (int): Células seguras que o jogador abriu.
        tamanho (int): Dimensão do tabuleiro (ex: 8 para 8x8).
        num_minas (int): Total de minas no tabuleiro.

    Retorna:
        int: A pontuação calculada.

    O que faz?
        Aplica uma lógica de negócio para gamificação. A pontuação é um indicador de
        desempenho que incentiva não apenas a vitória, mas também a rapidez e a
        eficiência (tamanho do tabuleiro).

    Conexão com os Requisitos do Trabalho:
        - Lógica de Negócio: Uma função dedicada a uma regra específica do "mundo real" da aplicação.
    """
    if status == 'Venceu':
        # Pontuação base para vitória, com bônus por dificuldade (tamanho)
        # e penalidade por tempo. Isso recompensa o jogador por assumir maiores desafios
        # e por ser rápido.
        score = 2000 + (tamanho * 100) - (tempo * 5)
        # Garante uma pontuação mínima em caso de vitória, mesmo que o tempo seja muito alto.
        return max(score, 100)
    elif status == 'Perdeu':
        # Em caso de derrota, o jogador ainda recebe pontos pelas células que conseguiu
        # revelar, valorizando o progresso parcial.
        score = celulas_reveladas_seguras * 20
        return score
    return 0  # Retorna 0 se o status for inesperado.

def adicionar_pontuacao(nome, status, tempo, celulas_reveladas_seguras, tamanho, num_minas):
    """
    Orquestra o processo de adicionar uma nova pontuação ao placar.

    Parâmetros:
        (Todos os dados relevantes de uma partida finalizada)

    O que faz?
        Esta função serve como um ponto de entrada centralizado. Ela valida os dados,
        chama a função de cálculo, carrega o placar existente, adiciona a nova
        entrada e salva o placar atualizado.

    Conexão com os Requisitos do Trabalho:
        - Cadastrar Novos Dados: Esta é a implementação direta do requisito de cadastro.
        - Orquestração de Funções: Demonstra como uma função pode coordenar outras
          para realizar uma tarefa complexa (validar -> calcular -> carregar -> adicionar -> salvar).
    """
    # Bloco de validação de dados (guarda de entrada) para garantir a integridade dos dados.
    if not isinstance(nome, str) or not nome.strip():
        print("Erro: O nome do jogador não pode ser vazio.")
        return
    if status not in ['Venceu', 'Perdeu']:
        print("Erro: Status do jogo inválido.")
        return
    # ... (outras validações)

    # 1. Calcula a pontuação chamando a função especializada.
    pontuacao = calcular_pontuacao(status, tempo, celulas_reveladas_seguras, tamanho, num_minas)

    # 2. Carrega os dados antigos do arquivo.
    placar_atual = carregar_placar()

    # 3. Cria um novo dicionário para a pontuação atual e o adiciona à lista.
    # Isso demonstra a manipulação da estrutura de dados composta.
    placar_atual.append({
        'nome': nome.strip(),
        'status': status,
        'tempo': round(tempo),
        'celulas_reveladas_seguras': celulas_reveladas_seguras,
        'pontuacao': pontuacao
    })

    # 4. Salva a lista atualizada de volta no arquivo.
    salvar_placar(placar_atual)
    print(f"\nParabéns, {nome.strip()}! Sua pontuação ({pontuacao} pontos) foi registrada.")

def exibir_placar():
    """
    Exibe o placar de líderes formatado no terminal.

    O que faz?
        Carrega as pontuações e as exibe de forma organizada em uma tabela,
        mostrando apenas os 10 melhores resultados para manter a exibição limpa.

    Conexão com os Requisitos do Trabalho:
        - Pesquisar Dados Cadastrados: Implementa o requisito de visualização/pesquisa.
        - Interagir com os Dados: Apresenta os dados de forma útil para o usuário.
        - Formatação de Saída: Demonstra o uso de f-strings para alinhar o texto
          e criar uma interface de texto (TUI) amigável.
    """
    print("\n--- PLACAR DE LÍDERES ---")
    placar = carregar_placar()
    if not placar:
        print("Ainda não há pontuações registradas.")
    else:
        # Cabeçalho da tabela, com alinhamento definido para cada coluna.
        print(f"{'Pos.':<4} {'Nome':<15} {'Status':<8} {'Tempo(s)':<9} {'Cels. Seg.':<10} {'Pontos':<8}")
        print("-" * 65)
        # Itera sobre as 10 primeiras entradas do placar (placar[:10]).
        for i, entrada in enumerate(placar[:10]):
            # Trunca nomes longos para não quebrar o layout da tabela.
            nome_exibicao = (entrada['nome'][:11] + '...') if len(entrada['nome']) > 14 else entrada['nome']
            print(f"{i+1:<4} {nome_exibicao:<15} {entrada['status']:<8} {entrada['tempo']:<9} {entrada['celulas_reveladas_seguras']:<10} {entrada['pontuacao']:<8}")
    print("-----------------------------------------------------------------\n")