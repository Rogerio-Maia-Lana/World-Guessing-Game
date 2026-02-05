import requests
import random


class ServicoAPI:
    URL = "https://restcountries.com/v3.1/all?fields=name,capital,population,region"

    def __init__(self):
        self.paises = self._carregar_paises()

    def _carregar_paises(self):
        resposta = requests.get(self.URL)
        resposta.raise_for_status()
        return resposta.json()

    def obter_pais_aleatorio(self):
        pais = random.choice(self.paises)

        nome = pais["name"]["common"]

        capital = pais.get("capital", ["Desconhecida"])
        capital = capital[0]

        populacao = pais.get("population", 0)

        return {
            "nome": nome,
            "capital": capital,
            "populacao": populacao
        }