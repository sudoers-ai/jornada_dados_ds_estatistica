# -*- coding: utf-8 -*-
"""
Onde o aluno grava a CONCLUSAO de cada etapa. No fim de cada notebook:

    from liga import responder
    responder(1, media_populacao=media, desvio_das_medias=dp, erro_padrao_teorico=ep)

A conferencia (make conferir e=N) le o que foi gravado e compara com o efeito
plantado (liga/referencia.json), com tolerancia. Enquanto o notebook nao roda,
nao ha resposta - e a etapa REPROVA. Nenhuma etapa passa so por subir o ambiente.

O arquivo fica em saida/respostas.json (fora do git).
"""
from __future__ import annotations

import json
import os

from liga.banco import C, F, SAIDA, V

ARQUIVO = os.path.join(SAIDA, "respostas.json")


def _ler():
    try:
        with open(ARQUIVO, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def _gravar(d):
    os.makedirs(SAIDA, exist_ok=True)
    with open(ARQUIVO, "w", encoding="utf-8") as fh:
        json.dump(d, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def responder(etapa, **valores):
    """Grava (ou atualiza) a sua conclusao da etapa. Depois: make conferir e=N.

    O que ainda esta em branco (None) nao e gravado, e o que voce ja tinha
    gravado antes continua valendo."""
    valores = {k: v for k, v in valores.items() if v is not None}
    if not valores:
        print("Nada a gravar ainda: preencha a celula «Sua vez» e rode de novo.")
        return
    d = _ler()
    atual = d.get(str(etapa), {})
    atual.update(valores)
    d[str(etapa)] = atual
    _gravar(d)
    print("%s✅ conclusao da etapa %s gravada%s %s(%s)%s"
          % (V, etapa, F, C, ", ".join(sorted(valores)), F))


def resposta(etapa):
    """O que foi gravado para a etapa (um dict), ou {} se nada."""
    return _ler().get(str(etapa), {})


def limpar():
    """Apaga TODAS as conclusoes gravadas (para refazer a trilha do zero)."""
    if os.path.exists(ARQUIVO):
        os.remove(ARQUIVO)
