import sqlite3
from datetime import datetime


class BancoDados:
    def __init__(self, nome_db="ranking.db"):
        self.conexao = sqlite3.connect(nome_db)
        self.cursor = self.conexao.cursor()
        self.criar_tabela()

    def criar_tabela(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS ranking (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                jogador TEXT NOT NULL,
                pontuacao INTEGER NOT NULL,
                data_hora TEXT NOT NULL
            )
        """)
        self.conexao.commit()
    def salvar_pontuacao(self, jogador, pontuacao):
        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        self.cursor.execute("""
            INSERT INTO ranking (jogador, pontuacao, data_hora)
            VALUES (?, ?, ?)
        """, (jogador, pontuacao, data_hora))

        self.conexao.commit()
    def buscar_top_5(self):
        self.cursor.execute("""
            SELECT jogador, pontuacao, data_hora
            FROM ranking
            ORDER BY pontuacao DESC
            LIMIT 5
        """)
        return self.cursor.fetchall()