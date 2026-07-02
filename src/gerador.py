# -*- coding: utf-8 -*-

import random


def gerar_chaves(n: int, seed: int) -> list:
    """Gera n chaves inteiras unicas a partir de uma seed fixa."""
    rng = random.Random(seed)
    return rng.sample(range(1, 10_000_001), n)


def gerar_registros(chaves: list) -> list:
    """Transforma lista de chaves em registros (chave, payload)."""
    return [(k, f"reg_{k}") for k in chaves]


def chaves_inexistentes(existentes: set, n: int, seed: int) -> list:
    """Gera n chaves que nao estao no conjunto de existentes."""
    rng = random.Random(seed + 1)
    resultado = []
    while len(resultado) < n:
        candidata = rng.randint(10_000_002, 99_999_999)
        if candidata not in existentes:
            resultado.append(candidata)
    return resultado


def selecionar_amostra(chaves: list, n: int, seed: int) -> list:
    """Seleciona n chaves aleatorias de uma lista existente."""
    rng = random.Random(seed + 2)
    return rng.sample(chaves, n)
