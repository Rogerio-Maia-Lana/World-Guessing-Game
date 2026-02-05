import tkinter as tk
from tkinter import ttk, messagebox


class JogoApp:
    def __init__(self, root, jogo, banco):
        self.root = root
        self.jogo = jogo
        self.banco = banco

        self.root.title("World Guessing Game")
        self.root.geometry("500x520")

        self._criar_widgets()
        self._nova_rodada()
        self._atualizar_ranking()

    def _criar_widgets(self):
        self.label_dica = tk.Label(self.root, text="Dica:", font=("Arial", 14))
        self.label_dica.pack(pady=10)

        self.entry_palpite = tk.Entry(self.root, font=("Arial", 12))
        self.entry_palpite.pack(pady=5)

        self.entry_jogador = tk.Entry(self.root, font=("Arial", 12))
        self.entry_jogador.insert(0, "Seu nome")
        self.entry_jogador.pack(pady=5)

        self.botao = tk.Button(
            self.root,
            text="Chutar",
            font=("Arial", 12),
            command=self._chutar
        )
        self.botao.pack(pady=10)

        self.label_resultado = tk.Label(self.root, text="", font=("Arial", 12))
        self.label_resultado.pack(pady=10)

        self.tree = ttk.Treeview(
            self.root,
            columns=("Jogador", "Pontos", "Data"),
            show="headings",
            height=5
        )

        self.tree.heading("Jogador", text="Jogador")
        self.tree.heading("Pontos", text="Pontos")
        self.tree.heading("Data", text="Data")

        self.tree.pack(pady=10)

    def _nova_rodada(self):
        dica = self.jogo.iniciar_rodada()
        self.label_dica.config(text=f"Dica: {dica}")
        self.entry_palpite.delete(0, tk.END)

    def _chutar(self):
        palpite = self.entry_palpite.get()
        jogador = self.entry_jogador.get()

        if not palpite or not jogador or jogador == "Seu nome":
            messagebox.showwarning("Aviso", "Preencha todos os campos.")
            return

        acertou, pontos = self.jogo.processar_palpite(palpite, jogador)

        if acertou:
            self.label_resultado.config(
                text=f"Acertou! Pontos: {pontos}",
                fg="green"
            )
            self._atualizar_ranking()
            self._nova_rodada()
        else:
            self.label_resultado.config(
                text="Errou! Tente novamente.",
                fg="red"
            )

    def _atualizar_ranking(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for jogador, pontos, data in self.banco.buscar_top_5():
            self.tree.insert("", tk.END, values=(jogador, pontos, data))