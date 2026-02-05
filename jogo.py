from datetime import datetime
import math


class Jogo:
    def __init__(self, api, banco):
        self.api = api
        self.banco = banco
        self.pais_atual = None
        self.inicio = None

    def iniciar_rodada(self):
        self.pais_atual = self.api.obter_pais_aleatorio()
        self.inicio = datetime.now()
        return self.pais_atual["capital"]

    def processar_palpite(self, palpite, jogador):
        fim = datetime.now()
        tempo = (fim - self.inicio).total_seconds()

        resposta = self.pais_atual["nome"].lower().strip()
        palpite = palpite.lower().strip()

        if palpite != resposta:
            return False, 0

        pontos = math.floor(1000 / max(tempo, 1))

        populacao = self.pais_atual["populacao"]
        if populacao > 0:
            pontos += int(math.log10(populacao))

        self.banco.salvar_pontuacao(jogador, pontos)
        return True, pontos