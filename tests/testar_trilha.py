# -*- coding: utf-8 -*-
"""
Executa os notebooks da trilha, em ordem, com a «Sua vez» preenchida.
Ferramenta de quem MANTEM o repositorio (precisa de liga/gabarito.py, que
scripts/trilha_privada.sh sobrepoe):

    make testar-com-solucao SOLUCOES=<pasta>

Antes, apaga as conclusoes gravadas (saida/respostas.json) e (re)gera os dados.
Falha se uma celula der erro, se uma conferencia nao fechar, ou se a prova de
uma etapa passar ANTES de a «Sua vez» dela ser preenchida.

Sem a pasta privada, use tests/testar_prova.py (como vem, tudo reprova).
"""
import os
import sys
import time

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.banco import C, F, R, V          # noqa: E402
from liga.conferir import conferiu         # noqa: E402
from liga.etapas import ETAPAS, notebook   # noqa: E402
from liga.dados import gerar               # noqa: E402
from liga.respostas import limpar          # noqa: E402


def main():
    try:
        from liga import gabarito
    except ImportError:
        print("%s❌ sem as respostas nao ha como rodar a trilha completa: use tests/testar_prova.py%s" % (R, F))
        return 1
    gerar()
    limpar()
    for n, _, _ in ETAPAS:
        if conferiu(n):
            print("%s❌ a prova da etapa %d passa antes de a «Sua vez» ser preenchida%s" % (R, n, F))
            return 1
        inicio = time.time()
        if not gabarito.executar(n):
            return 1
        print("%s✅ %s%s %s(%.0fs)%s" % (V, notebook(n), F, C, time.time() - inicio, F), flush=True)
    return 0 if conferiu(None, silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
