import tkinter as tk

janela = tk.Tk()
janela.title("Meu Primeiro Programa Gráfico")
janela.geometry("400x200") #Largura x Altura em pixels

rotulo = tk.Label(janela, text="Olá! Esta é uma janela gráfica.", font=("Arial", 12))
rotulo.pack(pady=20) #Espaçamento na vertical

janela.mainloop()