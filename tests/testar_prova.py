# -*- coding: utf-8 -*-
"""
Prova publica da trilha SEM solucao: com o ambiente recem-subido e nada feito,
nenhuma etapa pode passar. Serve ao make testar-sem-solucao e ao workflow
publico (.github/workflows/provas.yml). Nao imprime solucao, gabarito nem saida
de consulta: so o nome da etapa e reprovado/aprovado.

    python tests/testar_prova.py

Falha se alguma etapa passar sem o notebook ter rodado.
"""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.banco import F, R, V              # noqa: E402
from liga.conferir import conferiu          # noqa: E402
from liga.dados import gerar                # noqa: E402
from liga.etapas import ETAPAS, nome        # noqa: E402
from liga.respostas import limpar           # noqa: E402


def main():
    gerar()
    limpar()
    erros = []
    for n, _, _ in ETAPAS:
        if conferiu(n):
            erros.append(n)
            print("  %s❌ etapa %d (%s): passou SEM solucao%s" % (R, n, nome(n), F))
        else:
            print("  %s✅%s etapa %d (%s): reprova sem solucao" % (V, F, n, nome(n)))
    if erros:
        print("%s%d etapa(s) passaram sem solucao: a prova publica nao pode conter respostas.%s"
              % (R, len(erros), F))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
