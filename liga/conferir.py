# -*- coding: utf-8 -*-
"""
A prova de cada etapa.

    make conferir e=4        (no terminal)
    conferir(4)              (no notebook)
    make conferir            (todas)

A conferencia compara a CONCLUSAO que voce gravou (com responder(), ao fim do
notebook) com o efeito VERDADEIRO plantado nos dados (liga/referencia.json),
com tolerancia. Os dados sao deterministicos: o repositorio sabe qual e a
resposta certa. Se a sua conclusao for diferente, alguma coisa na analise nao
e o que o roteiro pede - e a conferencia da uma pista.

Enquanto o notebook da etapa nao roda, nao ha conclusao gravada: a etapa
reprova. Nenhuma etapa passa so por subir o ambiente.
"""
from __future__ import annotations

import json
import os
import sys

from liga.banco import A, C, F, N, R, RAIZ, V
from liga.etapas import ETAPAS, nome, notebook, pasta
from liga.respostas import resposta

_REF = None


def referencia():
    global _REF
    if _REF is None:
        with open(os.path.join(RAIZ, "liga", "referencia.json"), encoding="utf-8") as fh:
            _REF = json.load(fh)
    return _REF


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _f(x):
    if isinstance(x, float):
        return ("%.4f" % x).rstrip("0").rstrip(".").replace(".", ",")
    return str(x)


class _Relatorio:
    def __init__(self):
        self.linhas, self.pend = [], []

    def ok(self, texto):
        self.linhas.append("  %s✅%s %s" % (V, F, texto))

    def erro(self, texto, *detalhes):
        self.pend.append(texto)
        self.linhas.append("  %s❌%s %s" % (R, F, texto))
        for d in detalhes:
            self.linhas.append("       %s" % d)


def _compara(rel, chave, item, dado):
    """Compara UM item da etapa. 'dado' e o valor que o aluno gravou."""
    tipo = item.get("tipo", "numero")
    texto = item.get("texto", chave)
    dica = item.get("dica")
    detalhes = lambda: ([("dica: " + dica)] if dica else [])

    if tipo == "flag":
        if not isinstance(dado, bool):
            rel.erro("%s: escreva True ou False, sem aspas" % texto, *detalhes())
        elif dado == item["valor"]:
            rel.ok("%s: %s" % (texto, "sim" if dado else "nao"))
        else:
            rel.erro("%s: voce concluiu '%s', e não é o que os dados mostram"
                     % (texto, "sim" if dado else "nao"), *detalhes())
        return

    if tipo == "p_valor":
        v, alvo = _num(dado), item["valor"]
        if v is not None and abs(v - alvo) <= alvo * item.get("rel", 0.1):
            rel.ok("%s: %.3g" % (texto, v))
        else:
            zero = ("grave o p-valor sem arredondar",) if v == 0 else ()
            rel.erro("%s: %s não confere" % (texto, dado if v is None else "%.3g" % v), *zero, *detalhes())
        return

    if tipo == "minimo":
        v = _num(dado)
        if v is not None and v >= item["valor"]:
            rel.ok("%s: %s" % (texto, _f(int(v))))
        else:
            rel.erro("%s: %s, e o enunciado pede %d" % (texto, dado, item["valor"]), *detalhes())
        return

    if tipo == "escolha":
        esc = str(dado).strip().lower()
        if esc == str(item["valor"]).strip().lower():
            rel.ok("%s: %s" % (texto, dado))
        else:
            rel.erro("%s: voce escolheu '%s', e não é o que os dados pedem" % (texto, dado), *detalhes())
        return

    if tipo == "ic_contem":
        if not isinstance(dado, (list, tuple)) or len(dado) != 2:
            rel.erro("%s: grave o intervalo como [baixo, alto]" % texto, *detalhes())
            return
        lo, hi = _num(dado[0]), _num(dado[1])
        alvo = item["valor"]
        largura_max = item.get("largura_max")
        if lo is None or hi is None or lo > hi:
            rel.erro("%s: intervalo invalido %s" % (texto, dado))
        elif not (lo <= alvo <= hi):
            rel.erro("%s: o valor verdadeiro está FORA do seu intervalo [%s; %s]"
                     % (texto, _f(lo), _f(hi)), *detalhes())
        elif largura_max is not None and (hi - lo) > largura_max:
            rel.erro("%s: o intervalo [%s; %s] e largo demais para concluir algo"
                     % (texto, _f(lo), _f(hi)))
        elif "limites" in item and not all(abs(v - a) <= item["tol_limites"]
                                           for v, a in zip((lo, hi), item["limites"])):
            rel.erro("%s: os limites [%s; %s] não conferem" % (texto, _f(lo), _f(hi)), *detalhes())
        else:
            rel.ok("%s: [%s; %s] contem o valor verdadeiro %s" % (texto, _f(lo), _f(hi), _f(alvo)))
        return

    # numero (padrao)
    v = _num(dado)
    alvo = _num(item["valor"])
    if v is None:
        rel.erro("%s: '%s' nao e um numero" % (texto, dado), *detalhes())
        return
    tol = item.get("tol")
    if tol is None:
        tol = abs(alvo) * item.get("rel", 0.02)
    if abs(v - alvo) <= tol:
        rel.ok("%s: %s (esperado %s)" % (texto, _f(v), _f(alvo)))
    else:
        rel.erro("%s: %s não confere" % (texto, _f(v)), *detalhes())


def conferiu(etapa=None, silencioso=True):
    if etapa in (None, "", "todas"):
        return all([conferiu(n, silencioso) for n, _, _ in ETAPAS])
    try:
        etapa = int(etapa)
        assert 1 <= etapa <= len(ETAPAS)
    except (ValueError, AssertionError):
        print("%s❌ Nao conheco a etapa '%s'.%s Use um numero de 1 a %d." % (R, etapa, F, len(ETAPAS)))
        return False
    rel = _Relatorio()
    itens = referencia()[str(etapa)]["itens"]
    resp = resposta(etapa)
    if not resp:
        rel.erro("falta fazer a sua vez: abra %s, preencha a célula «Sua vez» e rode o notebook até o fim"
                 % notebook(etapa), "roteiro: %s/README.md" % pasta(etapa))
    else:
        for chave, item in itens.items():
            if chave not in resp:
                if item.get("novo"):    # gravado so a partir desta versao: quem ja concluiu continua concluido
                    continue
                rel.erro("falta %s" % item.get("texto", chave),
                         "abra %s, preencha a célula «Sua vez» e rode o notebook até o fim" % notebook(etapa))
            else:
                _compara(rel, chave, item, resp[chave])
    if not silencioso:
        print()
        print("%sConferindo a etapa %d%s  %s(%s)%s" % (N, etapa, F, C, nome(etapa), F))
        print()
        print("\n".join(rel.linhas))
        print()
        if rel.pend:
            print("%s❌ %d pendencia(s) na etapa %d.%s Corrija e confira de novo." % (R, len(rel.pend), etapa, F))
            print("   %sRoteiro: %s/README.md%s" % (C, pasta(etapa), F))
            print("   %s🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo "
                  "resolve. Leia o «Se deu errado» da etapa, rode make conferir e=%d para ver o que falta e peça "
                  "ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado "
                  "ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde "
                  "com uma dica enigmática, nunca com a resposta pronta.%s" % (C, etapa, F))
        else:
            print("%s✅ Etapa %d concluida!%s" % (V, etapa, F))
        print()
    return not rel.pend


def conferir(etapa=None):
    conferiu(etapa, silencioso=False)


def main():
    return 0 if conferiu(sys.argv[1] if len(sys.argv) > 1 else "todas", silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
