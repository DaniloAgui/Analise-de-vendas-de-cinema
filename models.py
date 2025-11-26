

# ===================================================================================
#                           MODELOS DO SISTEMA DE VENDAS
# ===================================================================================

DIAS_PERIODO = 7

class Filme:
    def __init__(self, nome):
        self.nome = nome.strip().title()
        self.vendas = [0] * DIAS_PERIODO
        self.total = 0

    def registrar_vendas(self, vendas_por_dia):
        '''Recebe uma lista com 7 valores.'''
        self.vendas = vendas_por_dia
        self.total = sum(vendas_por_dia)


class Estatisticas:
    def __init__(self, filmes):
        self.filmes = filmes
        self.total_geral = sum(f.total for f in filmes)
        self.media_por_filme = (
            self.total_geral / len(filmes) if filmes else 0 
        )
        
        self.melhor = max(filmes, key=lambda f: f.total)
        self.pior = min(filmes, key=lambda f: f.total)
        self.media_diaria = (
            self.total_geral / (len(filmes) * DIAS_PERIODO)
            if filmes else 0
        )
        