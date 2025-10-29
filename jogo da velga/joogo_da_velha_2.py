import tkinter as tk
from tkinter import messagebox
import math

# ----- Funções de lógica do jogo -----

def verificar_vitoria(tabuleiro, jogador):
    for i in range(3):
        if all(tabuleiro[i][j] == jogador for j in range(3)) or all(tabuleiro[j][i] == jogador for j in range(3)):
            return True
    if tabuleiro[0][0] == tabuleiro[1][1] == tabuleiro[2][2] == jogador:
        return True
    if tabuleiro[0][2] == tabuleiro[1][1] == tabuleiro[2][0] == jogador:
        return True
    return False

def movimentos_possiveis(tabuleiro):
    return [(i, j) for i in range(3) for j in range(3) if tabuleiro[i][j] == " "]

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
    return melhor_jogada

# ----- Interface gráfica -----

class JogoDaVelhaGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Jogo da Velha com IA 🤖")
        self.tabuleiro = [[" " for _ in range(3)] for _ in range(3)]
        self.botoes = [[None for _ in range(3)] for _ in range(3)]
        self.criar_interface()

    def criar_interface(self):
        for i in range(3):
            for j in range(3):
                botao = tk.Button(self.root, text=" ", font=("Arial", 32), width=3, height=1,
                                  command=lambda i=i, j=j: self.jogada_humana(i, j))
                botao.grid(row=i, column=j)
                self.botoes[i][j] = botao

    def jogada_humana(self, i, j):
        if self.tabuleiro[i][j] == " ":
            self.tabuleiro[i][j] = "X"
            self.botoes[i][j].config(text="X", state="disabled")
            if verificar_vitoria(self.tabuleiro, "X"):
                messagebox.showinfo("Fim de jogo", "🎉 Você venceu!")
                self.resetar()
                return
            elif not movimentos_possiveis(self.tabuleiro):
                messagebox.showinfo("Empate", "😐 Empate!")
                self.resetar()
                return

            # Jogada da IA
            i_ia, j_ia = jogada_ia(self.tabuleiro)
            self.tabuleiro[i_ia][j_ia] = "O"
            self.botoes[i_ia][j_ia].config(text="O", state="disabled")

            if verificar_vitoria(self.tabuleiro, "O"):
                messagebox.showinfo("Fim de jogo", "😔 A IA venceu!")
                self.resetar()
            elif not movimentos_possiveis(self.tabuleiro):
                messagebox.showinfo("Empate", "😐 Empate!")
                self.resetar()

    def resetar(self):
        self.tabuleiro = [[" " for _ in range(3)] for _ in range(3)]
        for i in range(3):
            for j in range(3):
                self.botoes[i][j].config(text=" ", state="normal")

# ----- Executar o jogo -----
if __name__ == "__main__":
    root = tk.Tk()
    jogo = JogoDaVelhaGUI(root)
    root.mainloop()
