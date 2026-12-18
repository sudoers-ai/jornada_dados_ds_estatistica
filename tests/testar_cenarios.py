# -*- coding: utf-8 -*-
"""
Testa os chamados do dia a dia (cenarios/), do jeito que o aluno faria.
Ferramenta de quem MANTEM o repositorio:

    make testar-cenarios            abre, reprova (tambem com o arquivo como veio), pede as dicas e desfaz cada chamado
    make testar-cenarios s=PASTA    e tambem roda PASTA/<c>.py como chamados/<c>.py e confere que passa;
                                    antes, cada PASTA/<c>.errada*.py, que a conferencia tem que recusar

As solucoes NAO ficam neste repositorio, que e publico. O estado do aluno
(.cenarios.json, chamados/ e dados/chamados/) e guardado antes e devolvido no
fim. Falha se um chamado nao abre, se a conferencia passa sem ter sido resolvido
(nem com o arquivo do chamado como veio), se aceita uma solucao errada, se a
solucao nao passa, ou se o desfazer deixa sobra em dados/chamados/.
"""
import contextlib
import glob
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import cenarios                  # noqa: E402
from liga.banco import R, V, F, C          # noqa: E402

ANSI = re.compile(r"\x1b\[[0-9;]*m")
PROBLEMAS = os.path.join(RAIZ, "dados", "chamados")


def rodar(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        codigo = cenarios.main(list(args))
    saida = ANSI.sub("", buf.getvalue())
    linhas = [l.strip() for l in saida.splitlines() if l.strip()]
    return codigo, (linhas[-1] if linhas else "")


def sobra_problemas():
    if not os.path.isdir(PROBLEMAS):
        return []
    return sorted(d for d in os.listdir(PROBLEMAS) if os.path.isdir(os.path.join(PROBLEMAS, d)))


def aplicar(caminho, c):
    """A solucao vira o arquivo do aluno e roda, como o make rodar."""
    destino = os.path.join(cenarios.TRABALHO, c + ".py")
    os.makedirs(cenarios.TRABALHO, exist_ok=True)
    shutil.copyfile(caminho, destino)
    p = subprocess.run([sys.executable, "-c",
                        "import runpy; runpy.run_path(%r, run_name='__main__')" % destino],
                       cwd=RAIZ, capture_output=True, text=True)
    return p.returncode, (p.stderr.strip().splitlines() or [""])[-1]


def main():
    solucoes = sys.argv[sys.argv.index("--solucoes") + 1] if "--solucoes" in sys.argv else None
    guarda = tempfile.mkdtemp()
    for nome in (".cenarios.json", "chamados", os.path.join("dados", "chamados")):
        origem = os.path.join(RAIZ, nome)
        destino = os.path.join(guarda, nome.replace(os.sep, "__"))
        if os.path.isdir(origem):
            shutil.copytree(origem, destino)
        elif os.path.isfile(origem):
            shutil.copy2(origem, destino)

    erros = []

    def falhou(c, texto):
        erros.append("%s: %s" % (c, texto))
        print("  %s❌ %s: %s%s" % (R, c, texto, F))

    try:
        rodar("abrir", "0")
        tem = cenarios.existentes()
        if not tem:
            falhou("-", "nenhum chamado em cenarios/")
        for c in tem:
            texto = cenarios.ler(c, "chamado.md")
            if not re.search(r"^\*\*De:\*\*", texto, re.M) or not texto.startswith("# "):
                falhou(c, "chamado.md sem '# Titulo' ou sem '**De:**'")
            for arq in ("dica1.md", "dica2.md", "dica3.md", "cenario.py"):
                if not os.path.isfile(os.path.join(cenarios.PASTA, c, arq)):
                    falhou(c, "falta cenarios/%s/%s" % (c, arq))
            cod, _ = rodar("conferir", c)
            if cod == 0:
                falhou(c, "a conferencia passou com o chamado fechado")
            cod, ultima = rodar("abrir", c)
            if cod != 0:
                falhou(c, "nao abriu: " + ultima)
                continue
            cod, ultima = rodar("conferir", c)
            if cod == 0 or not ultima.startswith("❌"):
                falhou(c, "a conferencia passou sem resolver")
            else:
                print("  %s✅%s %s reprova o problema: %s%s%s" % (V, F, c, C, ultima, F))
            modelo = os.path.join(cenarios.PASTA, c, "modelo.py")
            if os.path.isfile(modelo):
                aplicar(modelo, c)                 # o arquivo como veio (conclusao ingenua)
                cod, ultima = rodar("conferir", c)
                if cod == 0 or not ultima.startswith("❌"):
                    falhou(c, "a conferencia aceitou o arquivo do chamado como veio")
                else:
                    print("  %s✅%s %s reprova o arquivo como veio: %s%s%s" % (V, F, c, C, ultima, F))
            for n in range(1, 4):
                if rodar("dica", c)[0] != 0:
                    falhou(c, "make dica falhou na dica %d" % n)
            if solucoes:
                sol = os.path.join(RAIZ, solucoes, c + ".py")
                if not os.path.isfile(sol):
                    falhou(c, "sem solucao em %s" % sol)
                else:
                    for errada in sorted(glob.glob(os.path.join(RAIZ, solucoes, c + ".errada*.py"))):
                        nome = os.path.basename(errada)
                        cod, erro = aplicar(errada, c)
                        if cod != 0:
                            falhou(c, "%s deu erro: %s" % (nome, erro))
                            continue
                        cod, ultima = rodar("conferir", c)
                        if cod == 0 or not ultima.startswith("❌"):
                            falhou(c, "a conferencia aceitou %s" % nome)
                        else:
                            print("  %s✅%s %s recusa %s: %s%s%s" % (V, F, c, nome, C, ultima, F))
                    cod, erro = aplicar(sol, c)
                    if cod != 0:
                        falhou(c, "a solucao deu erro: " + erro)
                    else:
                        cod, ultima = rodar("conferir", c)
                        if cod != 0:
                            falhou(c, "a solucao nao passou: " + ultima)
                        else:
                            print("  %s✅%s %s aprova a solucao" % (V, F, c))
            rodar("abrir", "0")
            if c in sobra_problemas():
                falhou(c, "o desfazer deixou dados/chamados/%s" % c)
    finally:
        rodar("abrir", "0")
        for nome in (".cenarios.json", "chamados", os.path.join("dados", "chamados")):
            alvo = os.path.join(RAIZ, nome)
            if os.path.isdir(alvo):
                shutil.rmtree(alvo)
            elif os.path.isfile(alvo):
                os.remove(alvo)
            salvo = os.path.join(guarda, nome.replace(os.sep, "__"))
            if os.path.isdir(salvo):
                shutil.copytree(salvo, alvo)
            elif os.path.isfile(salvo):
                os.makedirs(os.path.dirname(alvo), exist_ok=True)
                shutil.copy2(salvo, alvo)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if erros:
        print("%s❌ %d problema(s) nos chamados.%s" % (R, len(erros), F))
        return 1
    print("%s✅ %d chamado(s) testados%s.%s" % (V, len(tem), " com as solucoes" if solucoes else "", F))
    return 0


if __name__ == "__main__":
    sys.exit(main())
