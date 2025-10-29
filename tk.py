import tkinter as tk
from tkinter import messagebox
import sqlite3

con = sqlite3.connect("pessoas.db")
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS pessoas (
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    nome TEXT NOT NULL
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS endereco (
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    pessoa_id INTEGER,
    endereco TEXT NOT NULL,
    FOREIGN KEY(pessoa_id) REFERENCES pessoas(id)
)
""")

con.commit()

def salvar_dados():
    nome = entrada_nome.get().strip()
    endereco = entrada_endereco.get().strip()

    if nome == "" or endereco == "":
        messagebox.showwarning("Atenção", "Preencha todos os campos!")
        return

    cur.execute("INSERT INTO pessoas (nome) VALUES (?)", (nome,))
    pessoa_id = cur.lastrowid

    cur.execute("INSERT INTO endereco (pessoa_id, endereco) VALUES (?, ?)", (pessoa_id, endereco))
    con.commit()

    messagebox.showinfo("Sucesso", f"Nome e endereço salvos com sucesso!")
    entrada_nome.delete(0, tk.END)
    entrada_endereco.delete(0, tk.END)

janela = tk.Tk()
janela.title("Cadastro de Nome e Endereço")
janela.geometry("300x220")

rotulo_nome = tk.Label(janela, text="Digite o nome:")
rotulo_nome.pack(pady=(10))
entrada_nome = tk.Entry(janela, width=30)
entrada_nome.pack(pady=5)

rotulo_endereco = tk.Label(janela, text="Digite o endereço:")
rotulo_endereco.pack(pady=(10))
entrada_endereco = tk.Entry(janela, width=30)
entrada_endereco.pack(pady=5)

botao_salvar = tk.Button(janela, text="Salvar", command=salvar_dados)
botao_salvar.pack(pady=10)

botao_sair = tk.Button(janela, text="Fechar", command=janela.destroy)
botao_sair.pack(pady=5)

janela.mainloop()

con.close()
