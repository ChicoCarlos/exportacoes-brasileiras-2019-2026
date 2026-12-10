#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lançador do projeto; não mantém cópias paralelas da lógica dos notebooks.

python executar.py --verificar
python executar.py --baixar-dados
python executar.py --etapa analise
python executar.py --etapa todas

Os notebooks são executados em kernels novos; seus resultados são salvos.
O diretório de trabalho do terminal não precisa coincidir com a raiz do projeto.
"""
from pathlib import Path
import argparse
import importlib.util
import subprocess
import sys

RAIZ = Path(__file__).resolve().parent
DADOS = RAIZ / "dados" / "brutos"
NOMES = [f"EXP_{a}.csv" for a in range(2019, 2027)] + [
    "NCM.csv", "NCM_SH.csv", "PAIS.csv", "PAIS_BLOCO.csv",
    "UF.csv", "UF_MUN.csv", "URF.csv",
]
MODULOS = ["pandas", "numpy", "matplotlib", "openpyxl", "requests", "nbformat",
           "nbclient", "ipykernel", "IPython", "jupyter_client"]


def verificar():
    """Verifica presença de arquivos e bibliotecas; não concilia dados com o MDIC."""
    faltantes = [n for n in NOMES if not (DADOS / n).is_file()]
    bibliotecas = [n for n in MODULOS if importlib.util.find_spec(n) is None]
    if faltantes:
        print("CSVs ausentes em dados/brutos/: " + ", ".join(faltantes))
    if bibliotecas:
        print("Bibliotecas ausentes: " + ", ".join(bibliotecas))
        print("Instale requirements.txt usando o Python do seu ambiente virtual.")
    if faltantes or bibliotecas:
        return False
    print(f"Ambiente: Python {sys.version.split()[0]}")
    print(f"Entradas: {len(NOMES)} CSVs presentes; originais não serão modificados.")
    print("Dependências encontradas. Esta verificação não certifica a completude dos dados.")
    return True


def executar_notebook(nome, timeout):
    import nbformat
    from nbclient import NotebookClient
    from jupyter_client import KernelManager

    class KernelMesmoPython(KernelManager):
        # Evita escolher por engano o Python global em vez do .venv do lançador.
        def format_kernel_cmd(self, extra_arguments=None):
            comando = super().format_kernel_cmd(extra_arguments)
            comando[0] = sys.executable
            return comando

    caminho = RAIZ / "notebooks" / nome
    notebook = nbformat.read(caminho, as_version=4)
    print(f"\nExecutando {nome} em sessão limpa...", flush=True)
    try:
        NotebookClient(
            notebook, timeout=timeout, kernel_name="python3",
            kernel_manager_class=KernelMesmoPython,
            resources={"metadata": {"path": str(RAIZ)}},
        ).execute()
    finally:
        # Salva também o erro na célula, caso haja falha, para facilitar o diagnóstico.
        nbformat.write(notebook, caminho)
    print(f"Concluído: notebooks/{nome}", flush=True)
    for celula in notebook.cells:
        for saida in celula.get("outputs", []):
            if saida.output_type == "stream":
                print(saida.text, end="" if saida.text.endswith("\n") else "\n")


def main():
    p = argparse.ArgumentParser(description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--etapa", choices=["validacao", "correspondencia", "analise", "exploracao", "todas"],
                   default="analise", help="Etapa executada; padrão: analise.")
    p.add_argument("--verificar", action="store_true", help="Só verificar arquivos e dependências; não baixa dados.")
    p.add_argument("--baixar-dados", action="store_true", help="Obter/conferir os 15 CSVs e encerrar, sem executar a análise.")
    p.add_argument("--timeout", type=int, default=1800,
                   help="Tempo máximo por célula em segundos; padrão: 1800.")
    args = p.parse_args()
    if args.timeout < 1:
        p.error("--timeout deve ser positivo.")
    if args.verificar and args.baixar_dados:
        p.error("Escolha --verificar ou --baixar-dados, não ambos.")
    if args.verificar:
        return 0 if verificar() else 1
    if any(importlib.util.find_spec(n) is None for n in MODULOS):
        verificar()
        return 1
    # O GitHub não contém os CSVs: preparar a versão exata antes de qualquer etapa.
    try:
        subprocess.run([sys.executable, str(RAIZ / "scripts" / "baixar_dados.py"),
                        "--destino", str(DADOS), "--cache", str(RAIZ / ".cache_exportacoes")],
                       cwd=RAIZ, check=True)
    except subprocess.CalledProcessError:
        return 1
    if not verificar():
        return 1
    if args.baixar_dados:
        return 0
    if args.etapa in ("validacao", "todas"):
        subprocess.run([sys.executable,
            str(RAIZ / "scripts" / "01_leitura_validacao_exportacoes.py"),
            "--entrada", str(DADOS), "--saida", str(RAIZ / "resultados")],
            cwd=RAIZ, check=True)
    if args.etapa in ("correspondencia", "todas"):
        executar_notebook("02_investigacao_correspondencia_sh.ipynb", args.timeout)
    if args.etapa in ("analise", "todas"):
        executar_notebook("03_analise_exportacoes_h1_h2.ipynb", args.timeout)
    if args.etapa in ("exploracao", "todas"):
        subprocess.run([sys.executable,
            str(RAIZ / "scripts" / "04_diagnostico_exploratorio.py"),
            "--entrada", str(DADOS), "--saida", str(RAIZ / "resultados")],
            cwd=RAIZ, check=True)
    print("\nResultados gravados em resultados/. Os CSVs originais foram preservados.")
    print("Ao regenerar as planilhas, abra-as no Excel/LibreOffice para recalcular e salvar as fórmulas.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
