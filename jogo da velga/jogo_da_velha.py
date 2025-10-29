import math

# Exibição do tabuleiro
def mostrar_tabuleiro(tabuleiro):
    for i in range(3):
        print(" | ".join(tabuleiro[i]))
        if i < 2:
            print("-" * 5)

# Verifica se há vencedor
def verificar_vitoria(tabuleiro, jogador):
    for i in range(3):
        if all([tabuleiro[i][j] == jogador for j in range(3)]) or all([tabuleiro[j][i] == jogador for j in range(3)]):
            return True
    if tabuleiro[0][0] == tabuleiro[1][1] == tabuleiro[2][2] == jogador:
        return True
    if tabuleiro[0][2] == tabuleiro[1][1] == tabuleiro[2][0] == jogador:
        return True
    return False

# Verifica se há espaços vazios
def movimentos_possiveis(tabuleiro):
    return [(i, j) for i in range(3) for j in range(3) if tabuleiro[i][j] == " "]

# Algoritmo minimax (IA)
def minimax(tabuleiro, profundidade, eh_maximizador):
    if verificar_vitoria(tabuleiro, "O"):
        return 1
    elif verificar_vitoria(tabuleiro, "X"):
        return -1
    elif not movimentos_possiveis(tabuleiro):
        return 0

    if eh_maximizador:
        melhor_valor = -math.inf
        for (i, j) in movimentos_possiveis(tabuleiro):
            tabuleiro[i][j] = "O"
            valor = minimax(tabuleiro, profundidade + 1, False)
            tabuleiro[i][j] = " "
            melhor_valor = max(melhor_valor, valor)
        return melhor_valor
    else:
        melhor_valor = math.inf
        for (i, j) in movimentos_possiveis(tabuleiro):
            tabuleiro[i][j] = "X"
            valor = minimax(tabuleiro, profundidade + 1, True)
            tabuleiro[i][j] = " "
            melhor_valor = min(melhor_valor, valor)
        return melhor_valor

# Jogada da IA
def jogada_ia(tabuleiro):
    melhor_valor = -math.inf
    melhor_jogada = None
    for (i, j) in movimentos_possiveis(tabuleiro):
        tabuleiro[i][j] = "O"
        valor = minimax(tabuleiro, 0, False)
        tabuleiro[i][j] = " "
        if valor > melhor_valor:
            melhor_valor = valor
            melhor_jogada = (i, j)
    tabuleiro[melhor_jogada[0]][melhor_jogada[1]] = "O"

# Função principal
def jogar():
    tabuleiro = [[" " for _ in range(3)] for _ in range(3)]
    jogador = "X"

    print("Bem-vindo ao Jogo da Velha!")
    print("Você é o X e a IA é o O.\n")

    while True:
        mostrar_tabuleiro(tabuleiro)
        if jogador == "X":
            try:
                linha = int(input("Digite a linha (0, 1, 2): "))
                coluna = int(input("Digite a coluna (0, 1, 2): "))
            except ValueError:
                print("Entrada inválida. Use números 0, 1 ou 2.")
                continue

            if (linha, coluna) in movimentos_possiveis(tabuleiro):
                tabuleiro[linha][coluna] = "X"
                if verificar_vitoria(tabuleiro, "X"):
                    mostrar_tabuleiro(tabuleiro)
                    print("🎉 Você venceu!")
                    break
                jogador = "O"
            else:
                print("Posição inválida, tente novamente.")
        else:
            print("\nIA está pensando...\n")
            jogada_ia(tabuleiro)
            if verificar_vitoria(tabuleiro, "O"):
                mostrar_tabuleiro(tabuleiro)
                print("😔 A IA venceu!")
                break
            jogador = "X"

        if not movimentos_possiveis(tabuleiro):
            mostrar_tabuleiro(tabuleiro)
            print("Empate!")
            break

if __name__ == "__main__":
    jogar()
