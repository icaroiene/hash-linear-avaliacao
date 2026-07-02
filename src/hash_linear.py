# -*- coding: utf-8 -*-

# Implementacao do Hash Linear (Litwin, 1980).
# Expande a tabela de forma incremental (um bucket por vez)
# conforme o fator de carga ultrapassa o limite alfa_max.

from src.pagina import Pagina


class HashLinear:
    """Tabela de espalhamento com expansao dinamica (Hash Linear de Litwin)."""

    N_INICIAL = 2  # numero inicial de buckets

    def __init__(self, P: int, alfa_max: float):
        self.P = P
        self.alfa_max = alfa_max
        self.N = self.N_INICIAL
        self.nivel = 0
        self.ponteiro_split = 0
        self.tabela = [Pagina(P) for _ in range(self.N)]
        self.total_registros = 0
        self.total_acessos_insercao = 0

    # -- funcoes de hash --

    def _hash(self, chave: int, nivel: int) -> int:
        """Funcao de hash para o nivel i: h_i(k) = k mod (N * 2^i)."""
        return chave % (self.N * (2 ** nivel))

    def _indice(self, chave: int) -> int:
        """Calcula o indice do bucket usando dois niveis de hash."""
        h = self._hash(chave, self.nivel)
        # se o bucket ja foi dividido nesta rodada, recalcula com h_{i+1}
        if h < self.ponteiro_split:
            h = self._hash(chave, self.nivel + 1)
        return h

    # -- metricas internas --

    def _total_paginas(self) -> int:
        total = 0
        for pagina in self.tabela:
            total += pagina.contar_paginas()
        return total

    def _total_paginas_overflow(self) -> int:
        total = 0
        for pagina in self.tabela:
            total += pagina.contar_paginas_overflow()
        return total

    def _fator_carga(self) -> float:
        tp = self._total_paginas()
        if tp == 0:
            return 0.0
        return self.total_registros / (tp * self.P)

    # -- operacoes principais --

    def inserir(self, registro: tuple) -> None:
        chave = registro[0]
        idx = self._indice(chave)
        contador = [0]
        self.tabela[idx].inserir(registro, contador)
        self.total_acessos_insercao += contador[0]
        self.total_registros += 1

        # dispara splits enquanto o fator de carga estiver acima do limite
        while self._fator_carga() > self.alfa_max:
            self._split()

    def _split(self) -> None:
        """Divide o bucket apontado pelo ponteiro de expansao."""
        # coleta todos os registros da cadeia (primaria + overflows)
        bucket_antigo = self.tabela[self.ponteiro_split]
        registros = bucket_antigo.coletar_registros()
        bucket_antigo.limpar()

        # cria novo bucket no final da tabela
        self.tabela.append(Pagina(self.P))

        # redistribui usando h_{nivel+1}
        contador_split = [0]
        for reg in registros:
            novo_idx = self._hash(reg[0], self.nivel + 1)
            self.tabela[novo_idx].inserir(reg, contador_split)
        self.total_acessos_insercao += contador_split[0]

        # avanca ponteiro de expansao
        self.ponteiro_split += 1
        # verifica se completou a rodada (todos os buckets originais divididos)
        if self.ponteiro_split == self.N * (2 ** self.nivel):
            self.ponteiro_split = 0
            self.nivel += 1

    def buscar(self, chave: int) -> tuple:
        """Retorna (registro_ou_None, acessos_a_paginas)."""
        idx = self._indice(chave)
        contador = [0]
        resultado = self.tabela[idx].buscar(chave, contador)
        return (resultado, contador[0])

    # -- estatisticas para os experimentos --

    def estatisticas(self) -> dict:
        n_primarias = len(self.tabela)
        n_overflow = self._total_paginas_overflow()
        total_pags = n_primarias + n_overflow
        capacidade_total = total_pags * self.P

        if capacidade_total > 0:
            fator_util = self.total_registros / capacidade_total
        else:
            fator_util = 0.0

        if total_pags > 0:
            pct_overflow = (n_overflow / total_pags) * 100.0
        else:
            pct_overflow = 0.0

        if self.total_registros > 0:
            media_ins = self.total_acessos_insercao / self.total_registros
        else:
            media_ins = 0.0

        return {
            "P": self.P,
            "alfa_max": self.alfa_max,
            "total_registros": self.total_registros,
            "paginas_primarias": n_primarias,
            "paginas_overflow": n_overflow,
            "total_paginas": total_pags,
            "fator_utilizacao": round(fator_util, 6),
            "percentual_overflow": round(pct_overflow, 4),
            "media_acessos_insercao": round(media_ins, 6),
            "nivel": self.nivel,
            "ponteiro_split": self.ponteiro_split,
        }
