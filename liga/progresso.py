# -*- coding: utf-8 -*-
"""O seu placar na trilha:  make progresso  ou  progresso()"""
from liga.banco import A, C, F, N, V
from liga.conferir import conferiu
from liga.etapas import ETAPAS
from liga.respostas import resposta


def progresso():
    feitas = 0
    print()
    print("%sO seu placar%s" % (N, F))
    print()
    for n, nome, _ in ETAPAS:
        ok = conferiu(n)
        if ok:
            feitas += 1
            estado = "%s✅ concluida%s" % (V, F)
        elif resposta(n):
            estado = "%s⚠️  com pendencias: make conferir e=%d%s" % (A, n, F)
        else:
            estado = "%s⏳ a fazer%s" % (C, F)
        print("  Etapa %d  %-38s %s" % (n, nome, estado))
    total = len(ETAPAS)
    print()
    print("  %s  %d de %d etapas concluidas" % ("█" * feitas + "░" * (total - feitas), feitas, total))
    if feitas == total:
        print("  %s🏁 Trilha completa. Siga para os desafios: desafios/desafios.md%s" % (V, F))
    print()


if __name__ == "__main__":
    progresso()
