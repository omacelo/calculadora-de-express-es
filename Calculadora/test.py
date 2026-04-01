import tkinter as tk

# 1. cria a janela
janela = tk.Tk()
janela.title('Calculadora')

# 2. cria os elementos (widgets)
botao = tk.Button(janela, text='Clique')
label = tk.Label(janela, text='Olá!')
entry = tk.Entry(janela)  # campo de texto

# 3. posiciona na tela
label.grid(row=0, column=0)
entry.grid(row=1, column=0)
botao.grid(row=2, column=0)

# 4. inicia o loop da janela
janela.mainloop()