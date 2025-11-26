import matplotlib.pyplot as plt
from models import Estatisticas

def gerar_grafico(filmes, caminho='static/grafico.png'):
    nomes = [f.nome for f in filmes]
    totais = [f.total for f in filmes]

    plt.figure(figsize=(10, 5))
    plt.bar(nomes, totais)
    plt.title("Vendas por Filme (Período de 7 Dias)")
    plt.xlabel("Filmes")
    plt.ylabel("Ingressos vendidos")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(caminho)
    plt.close()

def calcular_estatisticas(filmes):
    return Estatisticas(filmes)
