# -*- coding: utf-8 -*-

import sys
import os
import csv
import time

# adiciona raiz do projeto ao path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.hash_linear import HashLinear
from src.gerador import gerar_chaves, gerar_registros, chaves_inexistentes, selecionar_amostra
from src.metricas import salvar_csv

# parametros do experimento
VALORES_P = [10, 50, 100]
VALORES_ALFA = [0.60, 0.75, 0.90]
SEED = 2026
N_INSERCOES = 100_000
N_BUSCAS = 5_000
INTERVALO_SNAPSHOT = 10_000


def executar_experimento(P, alfa_max, registros, chaves, conjunto_chaves):
    """Executa um experimento com os parametros dados e retorna as metricas."""
    print(f"  P={P}, alfa_max={alfa_max} ... ", end="", flush=True)
    inicio = time.time()

    hl = HashLinear(P, alfa_max)
    snapshots = []

    # fase de insercao com coleta de snapshots
    for i, reg in enumerate(registros, 1):
        hl.inserir(reg)
        if i % INTERVALO_SNAPSHOT == 0:
            st = hl.estatisticas()
            snapshots.append({
                "P": P,
                "alfa_max": alfa_max,
                "n_inseridos": i,
                "percentual_overflow": st["percentual_overflow"],
                "fator_utilizacao": st["fator_utilizacao"],
            })

    stats = hl.estatisticas()

    # seleciona chaves para busca
    amostra_sucesso = selecionar_amostra(chaves, N_BUSCAS, SEED)
    amostra_falha = chaves_inexistentes(conjunto_chaves, N_BUSCAS, SEED)

    # buscas com sucesso
    total_acessos_sucesso = 0
    for k in amostra_sucesso:
        _, acessos = hl.buscar(k)
        total_acessos_sucesso += acessos

    # buscas sem sucesso
    total_acessos_falha = 0
    for k in amostra_falha:
        _, acessos = hl.buscar(k)
        total_acessos_falha += acessos

    media_sucesso = total_acessos_sucesso / N_BUSCAS
    media_falha = total_acessos_falha / N_BUSCAS

    duracao = time.time() - inicio
    print(f"concluido em {duracao:.1f}s")

    resultado = {
        "P": stats["P"],
        "alfa_max": stats["alfa_max"],
        "total_registros": stats["total_registros"],
        "paginas_primarias": stats["paginas_primarias"],
        "paginas_overflow": stats["paginas_overflow"],
        "total_paginas": stats["total_paginas"],
        "fator_utilizacao": stats["fator_utilizacao"],
        "percentual_overflow": stats["percentual_overflow"],
        "media_acessos_insercao": stats["media_acessos_insercao"],
        "media_acessos_sucesso": round(media_sucesso, 6),
        "media_acessos_falha": round(media_falha, 6),
    }

    return resultado, snapshots


def salvar_evolucao(todos_snapshots, caminho):
    """Salva snapshots de evolucao em CSV."""
    campos = ["P", "alfa_max", "n_inseridos", "percentual_overflow", "fator_utilizacao"]
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=campos)
        escritor.writeheader()
        for snap in todos_snapshots:
            escritor.writerow(snap)


def main():
    print("Gerando chaves ...")
    chaves = gerar_chaves(N_INSERCOES, SEED)
    registros = gerar_registros(chaves)
    conjunto_chaves = set(chaves)

    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    caminho_csv = os.path.join(raiz, "resultados", "experimentos.csv")
    caminho_evolucao = os.path.join(raiz, "resultados", "evolucao.csv")

    resultados = []
    todos_snapshots = []
    print(f"Executando {len(VALORES_P) * len(VALORES_ALFA)} experimentos:")
    for P in VALORES_P:
        for alfa_max in VALORES_ALFA:
            resultado, snapshots = executar_experimento(
                P, alfa_max, registros, chaves, conjunto_chaves
            )
            resultados.append(resultado)
            todos_snapshots.extend(snapshots)

    salvar_csv(resultados, caminho_csv)
    salvar_evolucao(todos_snapshots, caminho_evolucao)
    print(f"\nResultados salvos em {caminho_csv}")
    print(f"Evolucao salva em {caminho_evolucao}")

    # exibe tabela resumo
    print("\n{:<6} {:<10} {:<10} {:<10} {:<10} {:<12} {:<12} {:<12} {:<12}".format(
        "P", "alfa_max", "Prim", "Overfl", "FatUtil", "%Overflow", "InsIO", "BuscaOK", "BuscaFail"
    ))
    print("-" * 104)
    for r in resultados:
        print("{:<6} {:<10} {:<10} {:<10} {:<10.4f} {:<12.4f} {:<12.4f} {:<12.4f} {:<12.4f}".format(
            r["P"], r["alfa_max"], r["paginas_primarias"], r["paginas_overflow"],
            r["fator_utilizacao"], r["percentual_overflow"],
            r["media_acessos_insercao"],
            r["media_acessos_sucesso"], r["media_acessos_falha"]
        ))


if __name__ == "__main__":
    main()
