import tkinter as tk

janela = tk.Tk()
janela.title("Jogo da velha")
def verificar_vitoria(jogador):
    combinacoes = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    
    for combo in combinacoes:
        if (tabuleiro[combo[0]] == jogador and
            tabuleiro[combo[1]] == jogador and
            tabuleiro[combo[2]] == jogador):
            return True
    
    return False
def clique(posicao):
    global jogador, tabuleiro
    
    if tabuleiro[posicao] == "":
        tabuleiro[posicao] = jogador
        botoes[posicao]["text"] = jogador
        
        # Verificar vitória
        if verificar_vitoria(jogador):
            resultado["text"] = f"🏆 Jogador {jogador} venceu!"
            desativar_botoes()
            return
        
        # Verificar empate
        if "" not in tabuleiro:
            resultado["text"] = "🤝 Empate!"
            return
        
        jogador = "O" if jogador == "X" else "X"

def desativar_botoes():
    for botao in botoes:
        botao["state"] = "disabled"

def reniciar():
    global tabuleiro, jogador
    tabuleiro = [""] * 9
    jogador = "X"
    resultado["text"] = ""

    for botao in botoes:
        botao["text"] = ""
        botao["state"]= "normal"
        resultado =tk.Label(janela, text="")
        resultado.grid(row=3, column=0, columnspan=3)

        botao_reniciar = tk.Button(janela, text="🔄 Reiniciar", command=reniciar)
        botao_reniciar.grid(row=4, column=0, columnspan=3)

botoes = []
tabuleiro = [""] * 9
jogador = "X"

for i in range(9):
    botao = tk.Button(janela, text="", width=10, height=5, 
                      command=lambda i=i: clique(i))
    botao.grid(row=i//3, column=i%3)
    botoes.append(botao)
 
resultado = tk.Label(janela, text="")
resultado.grid(row=3, column=0, columnspan=3)
                      

janela.mainloop()
