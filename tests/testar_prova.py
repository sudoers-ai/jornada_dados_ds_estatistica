# -*- coding: utf-8 -*-
"""
Prova publica da trilha: do jeito que o aluno recebe, nenhuma etapa pode passar,
nem depois de rodar o notebook inteiro. Serve ao make testar-sem-solucao e ao
workflow publico (.github/workflows/provas.yml).

    python tests/testar_prova.py

Falha se alguma etapa passar sem a «Sua vez», ou se o notebook como vem parar
com erro. Os notebooks originais NAO sao alterados.
"""
import os
import sys

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.banco import F, R, V              # noqa: E402
from liga.conferir import conferiu          # noqa: E402
from liga.dados import gerar                # noqa: E402
from liga.etapas import ETAPAS, nome, notebook  # noqa: E402
from liga.respostas import limpar           # noqa: E402


def rodar(n):
    """Roda o notebook como vem (nada preenchido), so na memoria."""
    nb = nbformat.read(os.path.join(RAIZ, notebook(n)), as_version=4)
    if not any(c.cell_type == "code" and c.source.startswith("# ✋ SUA VEZ") for c in nb.cells):
        raise AssertionError("sem a celula «Sua vez»")
    ExecutePreprocessor(timeout=1800, kernel_name="python3").preprocess(
        nb, {"metadata": {"path": os.path.join(RAIZ, "notebooks")}})


def main():
    gerar()
    limpar()
    erros = []
    for n, _, _ in ETAPAS:
        if conferiu(n):
            erros.append(n)
            print("  %s❌ etapa %d (%s): passou sem o notebook rodar%s" % (R, n, nome(n), F))
            continue
        try:
            rodar(n)
        except Exception as e:      # noqa: BLE001
            erros.append(n)
            print("  %s❌ etapa %d (%s): o notebook como vem deu erro: %s%s"
                  % (R, n, nome(n), str(e)[-800:], F))
            continue
        if conferiu(n):
            erros.append(n)
            print("  %s❌ etapa %d (%s): passou SEM a «Sua vez»%s" % (R, n, nome(n), F))
        else:
            print("  %s✅%s etapa %d (%s): reprova como vem" % (V, F, n, nome(n)))
    limpar()
    if erros:
        print("%s%d etapa(s) com problema.%s" % (R, len(erros), F))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
