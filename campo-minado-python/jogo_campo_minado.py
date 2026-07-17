# jogo_campo_minado.py
#
# MÓDULO PRINCIPAL DO JOGO CAMPO MINADO
#
# Responsabilidade:
# Este módulo atua como o "maestro" da aplicação. Ele gerencia o fluxo principal:
# exibe o menu, captura a entrada do usuário, inicializa a partida, controla o loop
# de jogadas e, ao final, comunica-se com o módulo de placar para registrar o resultado.
#
# Requisitos do Trabalho Atendidos:
# - Orquestração de Módulos: Importa e utiliza funções dos outros dois módulos
#   ('placar' e 'tabuleiro_campo_minado').
# - Interação com o Usuário: Lida com todas as entradas de dados ('input') e saídas ('print').
# - Loop de Jogo: Contém a lógica principal que mantém o jogo em execução.

# Importa as funções específicas do módulo de tabuleiro.
from tabuleiro_campo_minado import criar_tabuleiro, imprimir_tabuleiro, revelar_celula, verificar_vitoria
# Importa o módulo de placar.
import placar
import time  # Para calcular o tempo de jogo.

def contar_celulas_seguras_reveladas(tabuleiro_visivel):
    """
    Função auxiliar para contar o número de células seguras já reveladas.

    Parâmetros:
        tabuleiro_visivel (list[list[str]]): A matriz que o jogador vê.

    Retorna:
        int: O número de células que não são minas e não estão mais escondidas.
             Esta informação é usada para o placar e para dar feedback ao jogador.
    """
    count = 0
    for linha in tabuleiro_visivel:
        for celula in linha:
            # Conta qualquer célula que não seja mais '-' (escondida) ou '*' (mina explodida).
            if celula not in ['-', '*']:
                count += 1
    return count

def main():
    """
    Função principal que executa o menu e o loop do jogo.
    """
    print("Bem-vindo ao Campo Minado!")
    # Loop infinito do menu principal. O loop só é quebrado quando o usuário escolhe sair.
    while True:
        escolha = input("\n1 - Novo Jogo\n2 - Ver Placar\n3 - Sair\nEscolha uma opção: ").strip()

        if escolha == '1':
            # --- BLOCO 1: NOVO JOGO ---
            # 1.1. Configuração da Dificuldade
            print("\nEscolha a dificuldade:")
            print("1 - Fácil (8x8, 10 minas)")
            print("2 - Médio (12x12, 25 minas)")
            print("3 - Difícil (16x16, 40 minas)")
            op = input("Opção: ").strip()
            if op == '1':
                tamanho, num_minas = 8, 10
            elif op == '2':
                tamanho, num_minas = 12, 25
            elif op == '3':
                tamanho, num_minas = 16, 40
            else:
                print("Opção inválida. Usando padrão Fácil.")
                tamanho, num_minas = 8, 10

            # 1.2. Inicialização das Estruturas de Dados do Jogo
            # Chama a função do módulo 'tabuleiro' para criar o tabuleiro com as minas.
            tabuleiro_real = criar_tabuleiro(tamanho, tamanho, num_minas)
            # Cria o tabuleiro que o jogador verá, inicialmente todo escondido.
            tabuleiro_visivel = [['-' for _ in range(tamanho)] for _ in range(tamanho)]
            jogo_em_andamento = True
            status_final = None # Variável para armazenar 'Venceu' ou 'Perdeu'.
            inicio_jogo = time.time() # Registra o momento de início da partida.

            # 1.3. Loop Principal da Partida
            while jogo_em_andamento:
                imprimir_tabuleiro(tabuleiro_visivel, tamanho)
                celulas_reveladas = contar_celulas_seguras_reveladas(tabuleiro_visivel)
                total_celulas_seguras = (tamanho * tamanho) - num_minas
                print(f"Progresso: {celulas_reveladas}/{total_celulas_seguras} células reveladas.")

                try:
                    # Captura e processa a jogada do usuário.
                    jogada_str = input("Digite a linha e coluna (ex: '0 0') ou 's' para sair: ").lower().split()
                    if jogada_str[0] == 's':
                        print("Jogo encerrado a pedido do jogador.")
                        status_final = 'Perdeu' # Desistir conta como derrota para o placar.
                        break

                    linha, coluna = int(jogada_str[0]), int(jogada_str[1])

                    # Validação da jogada
                    if not (0 <= linha < tamanho and 0 <= coluna < tamanho):
                        print("Coordenadas fora do tabuleiro. Tente novamente.")
                        continue
                    if tabuleiro_visivel[linha][coluna] != '-':
                        print("Essa célula já foi revelada. Tente outra.")
                        continue

                    # Chama a função do módulo 'tabuleiro' para processar a jogada.
                    atingiu_mina = revelar_celula(tabuleiro_real, tabuleiro_visivel, linha, coluna, tamanho, num_minas)

                    if atingiu_mina:
                        print("\n!!! BOOM! GAME OVER !!! Você acertou uma mina!")
                        imprimir_tabuleiro(tabuleiro_real, tamanho) # Mostra o gabarito.
                        jogo_em_andamento = False
                        status_final = 'Perdeu'
                    # Verifica a condição de vitória após cada jogada segura.
                    elif verificar_vitoria(tabuleiro_visivel, tamanho, num_minas):
                        print("\nParabéns! Você limpou o campo e venceu o jogo!")
                        imprimir_tabuleiro(tabuleiro_visivel, tamanho)
                        jogo_em_andamento = False
                        status_final = 'Venceu'

                except (ValueError, IndexError):
                    print("Entrada inválida. Por favor, digite a linha e a coluna separadas por espaço.")
                except Exception as e:
                    print(f"Ocorreu um erro inesperado: {e}")

            # 1.4. Bloco Pós-Jogo: Registro de Pontuação
            # Este bloco só é executado quando o loop da partida termina.
            if status_final:
                fim_jogo = time.time()
                tempo_total = fim_jogo - inicio_jogo
                nome_jogador = input("Digite seu nome para registrar no placar: ").strip()
                if not nome_jogador:
                    nome_jogador = "Jogador Anônimo"

                # Chama a função do módulo 'placar' para salvar os dados.
                # Demonstra a comunicação e a coesão entre os módulos.
                placar.adicionar_pontuacao(
                    nome=nome_jogador,
                    status=status_final,
                    tempo=tempo_total,
                    celulas_reveladas_seguras=contar_celulas_seguras_reveladas(tabuleiro_visivel),
                    tamanho=tamanho,
                    num_minas=num_minas
                )
                # Após registrar, exibe o placar atualizado.
                placar.exibir_placar()

        elif escolha == '2':
            # --- BLOCO 2: VER PLACAR ---
            # Simplesmente chama a função de exibição do módulo 'placar'.
            placar.exibir_placar()

        elif escolha == '3':
            # --- BLOCO 3: SAIR ---
            print("Obrigado por jogar! Até a próxima.")
            break # Quebra o loop do menu e encerra o programa.

        else:
            print("Opção inválida. Por favor, escolha 1, 2 ou 3.")

# Ponto de entrada padrão para um script Python.
# O código dentro deste 'if' só executa quando o arquivo é rodado diretamente.
if __name__ == "__main__":
    main()