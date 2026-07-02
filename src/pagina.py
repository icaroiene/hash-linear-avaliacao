# -*- coding: utf-8 -*-

# Modela uma pagina (bloco de disco) do Hash Linear.
# Cada pagina tem capacidade fixa de P registros.
# Overflow eh tratado por encadeamento de paginas extras.


class Pagina:
    """Simula uma pagina (bloco de disco) com capacidade fixa."""

    def __init__(self, capacidade: int):
        self.capacidade = capacidade
        self.registros = []
        self.overflow = None

    def esta_cheia(self) -> bool:
        return len(self.registros) >= self.capacidade

    def inserir(self, registro: tuple, contador: list) -> None:
        """Insere registro na pagina ou no overflow. Incrementa contador a cada acesso."""
        # cada acesso a uma pagina conta como uma operacao de I/O
        contador[0] += 1
        if not self.esta_cheia():
            self.registros.append(registro)
        else:
            # pagina cheia: encaminha para overflow
            if self.overflow is None:
                self.overflow = Pagina(self.capacidade)
            self.overflow.inserir(registro, contador)

    def buscar(self, chave: int, contador: list):
        """Busca pela chave na cadeia de paginas. Retorna o registro ou None."""
        # contabiliza acesso a esta pagina
        contador[0] += 1
        for reg in self.registros:
            if reg[0] == chave:
                return reg
        # chave nao encontrada nesta pagina: continua na cadeia de overflow
        if self.overflow is not None:
            return self.overflow.buscar(chave, contador)
        return None

    def coletar_registros(self) -> list:
        """Retorna todos os registros da cadeia (primaria + overflows)."""
        todos = list(self.registros)
        if self.overflow is not None:
            todos.extend(self.overflow.coletar_registros())
        return todos

    def contar_paginas(self) -> int:
        """Conta o total de paginas na cadeia (1 + overflows)."""
        if self.overflow is None:
            return 1
        return 1 + self.overflow.contar_paginas()

    def contar_paginas_overflow(self) -> int:
        """Conta apenas as paginas de overflow encadeadas."""
        if self.overflow is None:
            return 0
        return 1 + self.overflow.contar_paginas_overflow()

    def limpar(self):
        """Remove todos os registros e desencadeia overflows."""
        self.registros = []
        self.overflow = None
