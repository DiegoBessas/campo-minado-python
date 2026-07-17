# placar.py

import json
import os

ARQUIVO_PLACAR = 'placar.json'

def carregar_placar():
    """
    Carrega o placar do arquivo JSON.
    Retorna uma lista vazia se o arquivo não existir ou estiver vazio.
    """
    if not os.path.exists(ARQUIVO_PLACAR) or os.path.getsize(ARQUIVO_PLACAR) == 0:
        return []
    try:
        with open(ARQUIVO_PLACAR, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        # Lida com o caso de um arquivo JSON mal formatado
        print(f"Aviso: O arquivo '{ARQUIVO_PLACAR}' está corrompido ou mal formatado. Criando um novo placar.")
        return []

def salvar_placar(placar_data):
    """
    Salva os dados do placar no arquivo JSON.
    As pontuações são ordenadas por pontuacao (maior para o menor) antes de salvar.
    """
    # Ordena o placar pela pontuação (descendente)
    placar_data.sort(key=lambda x: x['pontuacao'], reverse=True)
    with open(ARQUIVO_PLACAR, 'w', encoding='utf-8') as f:
        json.dump(placar_data, f, indent=4, ensure_ascii=False)

def calcular_pontuacao(status, tempo, celulas_reveladas_seguras, tamanho, num_minas):
    """
    Calcula a pontuação baseada no status do jogo, tempo, células reveladas e tamanho do tabuleiro.
    """
    if status == 'Venceu':
        # Pontuação de vitória: Base + bônus por tamanho - penalidade por tempo
        # Exemplo: 2000 pontos base, +100 por tamanho do lado do tabuleiro, -5 por segundo
        score = 2000 + (tamanho * 100) - (tempo * 5)
        # Garante que a pontuação mínima de vitória não seja negativa
        return max(score, 100) # Pontuação mínima para vitória
    elif status == 'Perdeu':
        # Pontuação de derrota: Pontos por células seguras reveladas
        # Exemplo: 20 pontos por célula segura revelada
        score = celulas_reveladas_seguras * 20
        return score
    return 0 # Caso status seja inválido

def adicionar_pontuacao(nome, status, tempo, celulas_reveladas_seguras, tamanho, num_minas):
    """
    Adiciona uma nova pontuação ao placar.
    Parâmetros:
        nome (str): Nome do jogador.
        status (str): 'Venceu' ou 'Perdeu'.
        tempo (int/float): Tempo de jogo em segundos.
        celulas_reveladas_seguras (int): Número de células não-minas reveladas.
        tamanho (int): Tamanho do lado do tabuleiro (ex: 8 para 8x8).
        num_minas (int): Número total de minas no tabuleiro.
    """
    # Validações básicas de entrada
    if not isinstance(nome, str) or not nome.strip():
        print("Erro: O nome do jogador não pode ser vazio ou inválido.")
        return
    if status not in ['Venceu', 'Perdeu']:
        print("Erro: Status do jogo inválido. Deve ser 'Venceu' ou 'Perdeu'.")
        return
    if not isinstance(tempo, (int, float)) or tempo < 0:
        print("Erro: O tempo de jogo deve ser um número não negativo.")
        return
    if not isinstance(celulas_reveladas_seguras, int) or celulas_reveladas_seguras < 0:
        print("Erro: O número de células reveladas seguras deve ser um número inteiro não negativo.")
        return
    if not isinstance(tamanho, int) or tamanho <= 0:
        print("Erro: O tamanho do tabuleiro deve ser um número inteiro positivo.")
        return

    # Calcula a pontuação com base nos dados fornecidos
    pontuacao = calcular_pontuacao(status, tempo, celulas_reveladas_seguras, tamanho, num_minas)
    
    placar_atual = carregar_placar()
    placar_atual.append({
        'nome': nome.strip(),
        'status': status,
        'tempo': round(tempo), # Arredonda o tempo para facilitar a visualização
        'celulas_reveladas_seguras': celulas_reveladas_seguras,
        'pontuacao': pontuacao
    })
    salvar_placar(placar_atual)
    print(f"\nParabéns, {nome.strip()}! Sua pontuação ({pontuacao} pontos) foi registrada como '{status}'.")

def exibir_placar():
    """Exibe o placar de líderes."""
    print("\n--- PLACAR DE LÍDERES ---")
    placar = carregar_placar()
    if not placar:
        print("Ainda não há pontuações registradas.")
    else:
        # Cabeçalho formatado para alinhamento
        print(f"{'Pos.':<4} {'Nome':<15} {'Status':<8} {'Tempo(s)':<9} {'Cels. Seg.':<10} {'Pontos':<8}")
        print("-" * 65) # Linha de separação
        for i, entrada in enumerate(placar[:10]): # Mostra os 10 melhores
            nome_exibicao = entrada['nome']
            if len(nome_exibicao) > 14: # Limita o tamanho do nome para não quebrar a formatação
                nome_exibicao = nome_exibicao[:11] + '...'
            
            print(f"{i+1:<4} {nome_exibicao:<15} {entrada['status']:<8} {entrada['tempo']:<9} {entrada['celulas_reveladas_seguras']:<10} {entrada['pontuacao']:<8}")
    print("-----------------------------------------------------------------\n")