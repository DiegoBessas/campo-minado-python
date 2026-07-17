# jogo_campo_minado.py

# Certifique-se de que estas funções existem e são robustas em tabuleiro_campo_minado.py
from tabuleiro_campo_minado import criar_tabuleiro, imprimir_tabuleiro, revelar_celula, verificar_vitoria 
import placar # Importa seu novo módulo!
import time   # Para calcular o tempo de jogo

# --- Funções Auxiliares ---
def contar_celulas_seguras_reveladas(tabuleiro_visivel):
    """Conta quantas células seguras (não minas, não '-') foram reveladas no tabuleiro visível."""
    count = 0
    for linha in tabuleiro_visivel:
        for celula in linha:
            if celula not in ['-', '*']:
                count += 1
    return count

# --- Lógica Principal do Jogo ---
def main():
    print("Bem-vindo ao Campo Minado!")
    while True:
        escolha = input("\n1 - Novo Jogo\n2 - Ver Placar\n3 - Sair\nEscolha uma opção: ").strip()
        if escolha == '1':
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
            tabuleiro_real = criar_tabuleiro(tamanho, tamanho, num_minas)
            tabuleiro_visivel = [['-' for _ in range(tamanho)] for _ in range(tamanho)]
            total_celulas_nao_minas = (tamanho * tamanho) - num_minas
            jogo_em_andamento = True
            status_final = None
            inicio_jogo = time.time()
            while jogo_em_andamento:
                imprimir_tabuleiro(tabuleiro_visivel, tamanho)
                celulas_seguras_reveladas = contar_celulas_seguras_reveladas(tabuleiro_visivel)
                print(f"Células seguras reveladas: {celulas_seguras_reveladas}/{total_celulas_nao_minas}")
                try:
                    jogada = input("Digite a linha e coluna (ex: 0 0) ou 's' para sair: ").lower().split()
                    if jogada[0] == 's':
                        print("Jogo encerrado.")
                        jogo_em_andamento = False
                        break
                    linha, coluna = int(jogada[0]), int(jogada[1])
                    if not (0 <= linha < tamanho and 0 <= coluna < tamanho):
                        print("Coordenadas fora dos limites do tabuleiro. Tente novamente.")
                        continue
                    if tabuleiro_visivel[linha][coluna] != '-':
                        print("Célula já revelada ou marcada. Tente novamente.")
                        continue
                    atingiu_mina = revelar_celula(tabuleiro_real, tabuleiro_visivel, linha, coluna, tamanho, num_minas)
                    if atingiu_mina:
                        print("\n!!! GAME OVER !!! Você acertou uma mina!")
                        imprimir_tabuleiro(tabuleiro_real, tamanho)
                        jogo_em_andamento = False
                        status_final = 'Perdeu'
                    else:
                        celulas_seguras_reveladas = contar_celulas_seguras_reveladas(tabuleiro_visivel)
                        if verificar_vitoria(tabuleiro_visivel, tamanho, num_minas):
                            print("\nParabéns! Você venceu!")
                            imprimir_tabuleiro(tabuleiro_visivel, tamanho)
                            jogo_em_andamento = False
                            status_final = 'Venceu'
                except (ValueError, IndexError):
                    print("Entrada inválida. Digite a linha e coluna separadas por um espaço (ex: 0 0).")
                except Exception as e:
                    print(f"Ocorreu um erro inesperado: {e}")
            if status_final:
                fim_jogo = time.time()
                tempo_total = round(fim_jogo - inicio_jogo)
                nome_jogador = input("Digite seu nome para o placar: ").strip()
                if not nome_jogador:
                    nome_jogador = "Jogador Anônimo"
                import placar
                placar.adicionar_pontuacao(
                    nome=nome_jogador,
                    status=status_final,
                    tempo=tempo_total,
                    celulas_reveladas_seguras=contar_celulas_seguras_reveladas(tabuleiro_visivel),
                    tamanho=tamanho,
                    num_minas=num_minas
                )
                placar.exibir_placar()
        elif escolha == '2':
            import placar
            placar.exibir_placar()
        elif escolha == '3':
            print("Obrigado por jogar!")
            break
        else:
            print("Opção inválida. Por favor, escolha 1, 2 ou 3.")

if __name__ == "__main__":
    main()