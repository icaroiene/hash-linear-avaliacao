# -*- coding: utf-8 -*-

import csv


CAMPOS = [
    "P", "alfa_max", "total_registros",
    "paginas_primarias", "paginas_overflow", "total_paginas",
    "fator_utilizacao", "percentual_overflow",
    "media_acessos_insercao",
    "media_acessos_sucesso", "media_acessos_falha",
]


def salvar_csv(resultados: list, caminho: str) -> None:
    """Salva lista de dicionarios como CSV."""
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=CAMPOS)
        escritor.writeheader()
        for linha in resultados:
            escritor.writerow(linha)


def carregar_csv(caminho: str) -> list:
    """Carrega CSV e retorna lista de dicionarios."""
    with open(caminho, "r", encoding="utf-8") as f:
        leitor = csv.DictReader(f)
        dados = []
        for linha in leitor:
            # converte tipos
            linha["P"] = int(linha["P"])
            linha["alfa_max"] = float(linha["alfa_max"])
            linha["total_registros"] = int(linha["total_registros"])
            linha["paginas_primarias"] = int(linha["paginas_primarias"])
            linha["paginas_overflow"] = int(linha["paginas_overflow"])
            linha["total_paginas"] = int(linha["total_paginas"])
            linha["fator_utilizacao"] = float(linha["fator_utilizacao"])
            linha["percentual_overflow"] = float(linha["percentual_overflow"])
            linha["media_acessos_insercao"] = float(linha["media_acessos_insercao"])
            linha["media_acessos_sucesso"] = float(linha["media_acessos_sucesso"])
            linha["media_acessos_falha"] = float(linha["media_acessos_falha"])
            dados.append(linha)
        return dados

