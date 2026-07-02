# -*- coding: utf-8 -*-

import sys
import os
import csv

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from src.metricas import carregar_csv


# paleta de cores
CORES = {0.60: "#2563eb", 0.75: "#f59e0b", 0.90: "#10b981"}
LABELS_ALFA = {
    0.60: r"$\alpha^{max}=0.60$",
    0.75: r"$\alpha^{max}=0.75$",
    0.90: r"$\alpha^{max}=0.90$",
}
VALORES_P = [10, 50, 100]
VALORES_ALFA = [0.60, 0.75, 0.90]


def configurar_estilo():
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.alpha": 0.3,
        "font.size": 11,
        "font.family": "sans-serif",
        "axes.spines.top": False,
        "axes.spines.right": False,
    })


def extrair_valores(dados, campo):
    """Organiza os valores do campo por P e alfa_max."""
    matriz = {}
    for alfa in VALORES_ALFA:
        matriz[alfa] = []
        for p in VALORES_P:
            for d in dados:
                if d["P"] == p and abs(d["alfa_max"] - alfa) < 0.01:
                    matriz[alfa].append(d[campo])
    return matriz


def grafico_barras(dados, campo, titulo, ylabel, nome_arquivo, diretorio):
    """Gera grafico de barras agrupadas."""
    matriz = extrair_valores(dados, campo)

    x = np.arange(len(VALORES_P))
    largura = 0.25

    fig, ax = plt.subplots(figsize=(8, 5))
    for i, alfa in enumerate(VALORES_ALFA):
        barras = ax.bar(
            x + i * largura, matriz[alfa], largura,
            label=LABELS_ALFA[alfa], color=CORES[alfa], edgecolor="white", linewidth=0.5
        )
        # rotulos sobre as barras
        for barra in barras:
            h = barra.get_height()
            ax.annotate(
                f"{h:.2f}" if h < 100 else f"{h:.1f}",
                xy=(barra.get_x() + barra.get_width() / 2, h),
                xytext=(0, 4), textcoords="offset points",
                ha="center", va="bottom", fontsize=8
            )

    ax.set_xlabel("Tamanho da P\u00e1gina (P)")
    ax.set_ylabel(ylabel)
    ax.set_title(titulo)
    ax.set_xticks(x + largura)
    ax.set_xticklabels([str(p) for p in VALORES_P])
    ax.legend()

    plt.tight_layout()
    plt.savefig(os.path.join(diretorio, f"{nome_arquivo}.png"), dpi=300)
    plt.savefig(os.path.join(diretorio, f"{nome_arquivo}.pdf"))
    plt.close()
    print(f"  {nome_arquivo}.png salvo")


def carregar_evolucao(caminho):
    """Carrega CSV de evolucao e retorna lista de dicionarios."""
    with open(caminho, "r", encoding="utf-8") as f:
        leitor = csv.DictReader(f)
        dados = []
        for linha in leitor:
            linha["P"] = int(linha["P"])
            linha["alfa_max"] = float(linha["alfa_max"])
            linha["n_inseridos"] = int(linha["n_inseridos"])
            linha["percentual_overflow"] = float(linha["percentual_overflow"])
            linha["fator_utilizacao"] = float(linha["fator_utilizacao"])
            dados.append(linha)
        return dados


def grafico_evolucao(dados_evolucao, diretorio):
    """Gera grafico de evolucao do % de overflow ao longo das insercoes."""
    fig, axes = plt.subplots(1, 3, figsize=(14, 5), sharey=True)

    for idx_p, P in enumerate(VALORES_P):
        ax = axes[idx_p]
        for alfa in VALORES_ALFA:
            pontos = [d for d in dados_evolucao
                      if d["P"] == P and abs(d["alfa_max"] - alfa) < 0.01]
            pontos.sort(key=lambda d: d["n_inseridos"])
            xs = [d["n_inseridos"] for d in pontos]
            ys = [d["percentual_overflow"] for d in pontos]
            ax.plot(xs, ys, color=CORES[alfa], label=LABELS_ALFA[alfa],
                    linewidth=2, marker="o", markersize=4)

        ax.set_title(f"P = {P}")
        ax.set_xlabel("Registros inseridos")
        if idx_p == 0:
            ax.set_ylabel("% de p\u00e1ginas de overflow")
        ax.legend(fontsize=9)
        ax.grid(True, alpha=0.3)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    fig.suptitle("Evolu\u00e7\u00e3o do percentual de overflow durante as inser\u00e7\u00f5es",
                 fontsize=13, fontweight="bold", y=1.02)
    plt.tight_layout()
    plt.savefig(os.path.join(diretorio, "evolucao_overflow.png"), dpi=300,
                bbox_inches="tight")
    plt.savefig(os.path.join(diretorio, "evolucao_overflow.pdf"),
                bbox_inches="tight")
    plt.close()
    print("  evolucao_overflow.png salvo")


def main():
    configurar_estilo()

    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    caminho_csv = os.path.join(raiz, "resultados", "experimentos.csv")
    caminho_evolucao = os.path.join(raiz, "resultados", "evolucao.csv")
    diretorio = os.path.join(raiz, "resultados")

    dados = carregar_csv(caminho_csv)
    print("Gerando gr\u00e1ficos:")

    grafico_barras(
        dados, "media_acessos_sucesso",
        "Custo m\u00e9dio de busca com sucesso",
        "P\u00e1ginas acessadas (m\u00e9dia)",
        "busca_sucesso", diretorio
    )

    grafico_barras(
        dados, "media_acessos_falha",
        "Custo m\u00e9dio de busca sem sucesso",
        "P\u00e1ginas acessadas (m\u00e9dia)",
        "busca_falha", diretorio
    )

    grafico_barras(
        dados, "fator_utilizacao",
        "Fator de utiliza\u00e7\u00e3o de espa\u00e7o",
        "Fator de utiliza\u00e7\u00e3o",
        "fator_utilizacao", diretorio
    )

    grafico_barras(
        dados, "percentual_overflow",
        "Percentual de p\u00e1ginas de overflow",
        "% de p\u00e1ginas de overflow",
        "percentual_overflow", diretorio
    )

    grafico_barras(
        dados, "media_acessos_insercao",
        "Custo m\u00e9dio de inser\u00e7\u00e3o (p\u00e1ginas acessadas)",
        "P\u00e1ginas acessadas (m\u00e9dia)",
        "custo_insercao", diretorio
    )

    # grafico de evolucao temporal
    if os.path.exists(caminho_evolucao):
        dados_evolucao = carregar_evolucao(caminho_evolucao)
        grafico_evolucao(dados_evolucao, diretorio)

    print("Conclu\u00eddo.")


if __name__ == "__main__":
    main()
