# -*- coding: utf-8 -*-

import sys
import os
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.pagina import Pagina
from src.hash_linear import HashLinear
from src.gerador import gerar_chaves, gerar_registros


def teste_pagina():
    """Testa insercao, overflow e busca na classe Pagina."""
    p = Pagina(3)
    c = [0]
    for i in range(7):
        p.inserir((i, f"r{i}"), c)

    assert p.contar_paginas() == 3, f"Esperado 3 paginas, obteve {p.contar_paginas()}"
    assert p.contar_paginas_overflow() == 2
    assert len(p.coletar_registros()) == 7

    # busca existente
    cb = [0]
    r = p.buscar(6, cb)
    assert r is not None and r[0] == 6
    assert cb[0] == 3  # percorre 3 paginas

    # busca inexistente
    cb2 = [0]
    r2 = p.buscar(99, cb2)
    assert r2 is None
    assert cb2[0] == 3

    print("  [OK] teste_pagina")


def teste_enderecamento():
    """Verifica funcoes de hash com valores calculados a mao."""
    hl = HashLinear(P=10, alfa_max=0.75)

    # N=2, nivel=0, ponteiro=0
    assert hl._indice(7) == 1
    assert hl._indice(4) == 0

    # simula ponteiro=1
    hl.ponteiro_split = 1
    hl.tabela.append(Pagina(hl.P))
    assert hl._indice(4) == 0   # 4%2=0 <1 -> 4%4=0
    assert hl._indice(6) == 2   # 6%2=0 <1 -> 6%4=2
    assert hl._indice(5) == 1   # 5%2=1 >=1 -> 1

    print("  [OK] teste_enderecamento")


def teste_split():
    """Verifica redistribuicao apos splits."""
    hl = HashLinear(P=2, alfa_max=0.75)
    for k in [0, 2, 4, 1, 3, 5, 6, 7]:
        hl.inserir((k, f"r{k}"))

    # verifica que todos os registros sao encontrados
    for k in [0, 2, 4, 1, 3, 5, 6, 7]:
        reg, _ = hl.buscar(k)
        assert reg is not None, f"Chave {k} nao encontrada apos split"

    print("  [OK] teste_split")


def teste_integridade_100k():
    """Insere 100k registros e busca todos. Nenhuma falha permitida."""
    print("  teste_integridade_100k (pode demorar) ...", end="", flush=True)
    t0 = time.time()

    chaves = gerar_chaves(100_000, 2026)
    regs = gerar_registros(chaves)
    hl = HashLinear(50, 0.75)

    for r in regs:
        hl.inserir(r)

    falhas = 0
    for k in chaves:
        reg, _ = hl.buscar(k)
        if reg is None:
            falhas += 1

    t1 = time.time()
    assert falhas == 0, f"{falhas} chaves nao encontradas!"
    print(f" OK ({t1-t0:.1f}s)")


def teste_chaves_inexistentes():
    """Busca chaves que nao foram inseridas. Todas devem retornar None."""
    hl = HashLinear(10, 0.75)
    for k in range(100):
        hl.inserir((k, f"r{k}"))

    for k in range(1000, 1050):
        reg, acessos = hl.buscar(k)
        assert reg is None, f"Chave {k} nao deveria existir"
        assert acessos >= 1

    print("  [OK] teste_chaves_inexistentes")


def main():
    print("Executando testes de corretude:")
    teste_pagina()
    teste_enderecamento()
    teste_split()
    teste_chaves_inexistentes()
    teste_integridade_100k()
    print("Todos os testes passaram.")


if __name__ == "__main__":
    main()
