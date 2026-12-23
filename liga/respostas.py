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


def _para_json(o):
    """Os tipos do numpy (numero, True/False, lista) viram os tipos comuns do Python."""
    if hasattr(o, "tolist"):
        return o.tolist()
    raise TypeError(type(o).__name__)


def _cabe(valor):
    try:
        json.dumps(valor, default=_para_json)
        return True
    except (TypeError, ValueError):
        return False


def _gravar(d):
    """Monta o texto inteiro antes e troca o arquivo de uma vez: ou grava tudo, ou nada muda."""
    texto = json.dumps(d, ensure_ascii=False, indent=1, default=_para_json) + "\n"
    os.makedirs(os.path.dirname(ARQUIVO), exist_ok=True)
    with open(ARQUIVO + ".novo", "w", encoding="utf-8") as fh:
        fh.write(texto)
    os.replace(ARQUIVO + ".novo", ARQUIVO)


def responder(etapa, **valores):
    """Grava (ou atualiza) a sua conclusao da etapa. Depois: make conferir e=N.

    O que ainda esta em branco (None) nao e gravado, e o que voce ja tinha
    gravado antes continua valendo."""
    valores = {k: v for k, v in valores.items() if v is not None}
    if not valores:
        print("Nada a gravar ainda: preencha a celula «Sua vez» e rode de novo.")
        return
    ruins = sorted(k for k, v in valores.items() if not _cabe(v))
    if ruins:
        print("Nada gravado: %s precisa ser um numero, um texto, True/False ou uma lista simples. "
              "O que voce ja tinha gravado continua valendo." % ", ".join(ruins))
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
