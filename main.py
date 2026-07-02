# -*- coding: utf-8 -*-

import os
import sys
import shutil
import subprocess

RAIZ = os.path.dirname(os.path.abspath(__file__))


def executar_testes():
    print("=" * 60)
    print("FASE 1: Testes de corretude")
    print("=" * 60)
    resultado = subprocess.run(
        [sys.executable, os.path.join(RAIZ, "testes", "teste_corretude.py")],
        cwd=RAIZ
    )
    if resultado.returncode != 0:
        print("ERRO: Testes falharam. Abortando.")
        sys.exit(1)


def executar_experimentos():
    print()
    print("=" * 60)
    print("FASE 2: Bateria experimental")
    print("=" * 60)
    subprocess.run(
        [sys.executable, os.path.join(RAIZ, "experimentos", "executar.py")],
        cwd=RAIZ
    )


def gerar_graficos():
    print()
    print("=" * 60)
    print("FASE 3: Geracao de graficos")
    print("=" * 60)
    subprocess.run(
        [sys.executable, os.path.join(RAIZ, "experimentos", "graficos.py")],
        cwd=RAIZ
    )


def copiar_figuras():
    print()
    print("=" * 60)
    print("FASE 4: Copiando figuras para o relatorio")
    print("=" * 60)
    origem = os.path.join(RAIZ, "resultados")
    destino = os.path.join(RAIZ, "relatorio", "figuras")
    os.makedirs(destino, exist_ok=True)

    for arq in os.listdir(origem):
        if arq.endswith((".png", ".pdf")):
            shutil.copy2(os.path.join(origem, arq), os.path.join(destino, arq))
            print(f"  {arq} -> relatorio/figuras/")

    print("Concluido.")


if __name__ == "__main__":
    executar_testes()
    executar_experimentos()
    gerar_graficos()
    copiar_figuras()
    print()
    print("Pipeline concluido com sucesso.")
