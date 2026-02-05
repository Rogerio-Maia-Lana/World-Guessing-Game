import tkinter as tk
from servico_api import ServicoAPI
from banco_dados import BancoDados
from jogo import Jogo
from interface import JogoApp


def main():
    root = tk.Tk()

    api = ServicoAPI()
    banco = BancoDados()
    jogo = Jogo(api, banco)

    app = JogoApp(root, jogo, banco)

    root.mainloop()


if __name__ == "__main__":
    main()