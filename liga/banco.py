# -*- coding: utf-8 -*-
"""Caminhos e cores da disciplina. Nao ha banco de dados aqui: os dados sao
arquivos em dados/, gerados do momento da Liga (ver gerador/extensao_estatistica.py)."""
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(RAIZ, "dados")
SAIDA = os.path.join(RAIZ, "saida")

# cores ANSI (as mesmas dos outros repositorios da Jornada)
V, A, R, C, N, F = "\033[92m", "\033[93m", "\033[91m", "\033[90m", "\033[1m", "\033[0m"
