# Hash Linear - Avaliacao Experimental

Trabalho pratico de IC0004 (Algoritmos e Estruturas de Dados, UFBA 2026.1).

Implementacao do metodo de Hash Linear (Litwin, 1980) com avaliacao
experimental do impacto do tamanho da pagina (P) e do limite do fator
de carga (alfa_max) no desempenho.

## Requisitos

- Python 3.9+
- matplotlib
- numpy

```
pip install -r requirements.txt
```

## Execucao

Executar o pipeline completo (testes, experimentos, graficos):

```
python3 main.py
```

Ou executar cada etapa separadamente:

```
python3 testes/teste_corretude.py
python3 experimentos/executar.py
python3 experimentos/graficos.py
```

## Estrutura

```
src/              Implementacao do Hash Linear
experimentos/     Scripts de avaliacao e graficos
testes/           Testes de corretude
resultados/       CSVs e graficos gerados
relatorio/        Artigo cientifico (LaTeX)
```

## Parametros testados

| Parametro  | Valores            |
|------------|--------------------|
| P          | 10, 50, 100        |
| alfa_max   | 0.60, 0.75, 0.90   |
| Insercoes  | 100.000 registros  |
| Buscas     | 5.000 + 5.000      |
