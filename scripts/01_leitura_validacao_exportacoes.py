#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Etapa 1 — leitura e validação das exportações brasileiras (2019–2026).

Baseado no código inicial do pesquisador: imports, Path, arquivos anuais,
tipos de códigos e leitura em chunks. Não carrega os oito anos na memória.

Uso a partir da raiz do projeto:
  python scripts/01_leitura_validacao_exportacoes.py

Somente validar, sem criar arquivos:
  python scripts/01_leitura_validacao_exportacoes.py --sem-exportar

Também gerar o CSV consolidado (opcional; ocupa espaço adicional):
  python scripts/01_leitura_validacao_exportacoes.py --consolidar

Dependências: pandas, numpy, matplotlib e openpyxl. O openpyxl é usado como
engine do pandas; não é necessário importar Workbook. Matplotlib fica
preparado para a etapa posterior de gráficos.

Saídas da execução: controle_leitura_exportacoes.xlsx e, somente com
--consolidar, EXP_2019_2026.csv. Cada saída é escrita em arquivo temporário
e substituída somente após a validação. Os arquivos de entrada não mudam.

Escopo: preparação de H1 (destinos) e H2 (produtos), sem câmbio/IBOV,
rankings, deduplicação, harmonização histórica ou inferência causal.
"""

# 1. Configurações e importação das bibliotecas usadas
import argparse
import os
import tempfile
from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ANOS = range(2019, 2027)
RAIZ_PROJETO = Path(__file__).resolve().parents[1]
PASTA_ENTRADA = RAIZ_PROJETO / "dados" / "brutos"
PASTA_SAIDA = RAIZ_PROJETO / "resultados"

# Códigos como texto preservam zeros à esquerda.
TIPOS_CODIGO = {
    "CO_ANO": "string", "CO_MES": "string", "CO_NCM": "string",
    "CO_UNID": "string", "CO_PAIS": "string", "SG_UF_NCM": "string",
    "CO_VIA": "string", "CO_URF": "string",
}
MEDIDAS = ["QT_ESTAT", "KG_LIQUIDO", "VL_FOB"]
COLUNAS_ESPERADAS = list(TIPOS_CODIGO) + MEDIDAS
# Medidas também entram como texto para validar antes de converter.
TIPOS_LEITURA = {**TIPOS_CODIGO, **{c: "string" for c in MEDIDAS}}
LARGURAS_CODIGO = {
    "CO_ANO": 4, "CO_MES": 2, "CO_NCM": 8, "CO_UNID": 2,
    "CO_PAIS": 3, "CO_VIA": 2, "CO_URF": 7,
}
CADASTROS = {
    "NCM.csv": ("CO_NCM", True),
    "NCM_SH.csv": ("CO_SH6", True),
    "PAIS.csv": ("CO_PAIS", True),
    "PAIS_BLOCO.csv": ("CO_PAIS", False),  # Um país pode ter vários blocos.
    "UF.csv": ("SG_UF", True),
    "UF_MUN.csv": ("CO_MUN_GEO", True),
    "URF.csv": ("CO_URF", True),
}


def obter_argumentos():
    parser = argparse.ArgumentParser(description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--entrada", type=Path, default=PASTA_ENTRADA,
                        help="Pasta dos CSVs (padrão: dados/brutos, relativo ao projeto).")
    parser.add_argument("--saida", type=Path, default=PASTA_SAIDA)
    parser.add_argument("--chunksize", type=int, default=500_000)
    parser.add_argument("--consolidar", action="store_true")
    parser.add_argument("--sem-exportar", action="store_true")
    args = parser.parse_args()
    if args.chunksize < 1:
        parser.error("--chunksize deve ser positivo.")
    if args.sem_exportar and args.consolidar:
        parser.error("--sem-exportar e --consolidar são incompatíveis.")
    if args.entrada.resolve() == args.saida.resolve():
        parser.error("Use pastas diferentes para entrada e saída.")
    return args


# 2. Localização e conferência dos arquivos

def conferir_arquivos(pasta):
    arquivos = [pasta / f"EXP_{ano}.csv" for ano in ANOS]
    faltantes = [p.name for p in arquivos if not p.is_file()]
    faltantes += [nome for nome in CADASTROS if not (pasta / nome).is_file()]
    if faltantes:
        raise FileNotFoundError(f"Arquivos não encontrados: {faltantes}")
    return arquivos


def carregar_cadastros(pasta):
    tabelas, controles = {}, []
    for nome, (chave, unica) in CADASTROS.items():
        # Codificação que leu corretamente os cadastros enviados.
        tabela = pd.read_csv(pasta / nome, sep=";", encoding="cp1252", dtype="string")
        if chave not in tabela.columns:
            raise ValueError(f"{nome}: coluna obrigatória ausente: {chave}")
        ausentes = int(tabela[chave].isna().sum())
        repeticoes = int(tabela[chave].duplicated().sum())
        if ausentes or (unica and repeticoes):
            raise ValueError(f"{nome}: chave inválida; ausentes={ausentes}, "
                             f"repetições={repeticoes}.")
        tabelas[nome] = tabela
        controles.append({"arquivo": nome, "registros": len(tabela), "chave": chave,
                          "chave_deve_ser_unica": unica,
                          "repeticoes_da_chave": repeticoes,
                          "codificacao_leitura": "cp1252"})
    for nome, cols in {"NCM.csv": ["CO_SH6"],
                       "NCM_SH.csv": ["CO_SH4", "CO_SH2"]}.items():
        if not set(cols).issubset(tabelas[nome].columns):
            raise ValueError(f"{nome}: faltam colunas de hierarquia: {cols}")
    return tabelas, controles


# 3. Validação de cada bloco, sem imputação ou exclusão de registros

def validar_bloco(bloco, ano, contexto):
    faltas = bloco.isna().sum()
    if faltas.any():
        raise ValueError(f"{contexto}: campos ausentes: {faltas[faltas.gt(0)].to_dict()}")
    for coluna, largura in LARGURAS_CODIGO.items():
        valido = bloco[coluna].str.fullmatch(rf"[0-9]{{{largura}}}", na=False)
        if not valido.all():
            exemplos = bloco.loc[~valido, coluna].head(3).tolist()
            raise ValueError(f"{contexto}: formato inválido em {coluna}: {exemplos}")
    if not bloco["SG_UF_NCM"].str.fullmatch(r"[A-Z]{2}", na=False).all():
        raise ValueError(f"{contexto}: formato inválido em SG_UF_NCM.")
    if not bloco["CO_ANO"].eq(str(ano)).all():
        raise ValueError(f"{contexto}: CO_ANO diverge do nome do arquivo.")
    if not bloco["CO_MES"].isin([f"{m:02d}" for m in range(1, 13)]).all():
        raise ValueError(f"{contexto}: mês fora de 01–12.")
    for coluna in MEDIDAS:
        valido = bloco[coluna].str.fullmatch(r"[0-9]+", na=False)
        if not valido.all():
            raise ValueError(f"{contexto}: {coluna} tem valor não inteiro, negativo "
                             "ou fora do formato esperado; investigue a fonte.")
        # Conversão direta a inteiros, sem float nem errors='coerce'.
        try:
            bloco[coluna] = bloco[coluna].astype("int64")
        except (ValueError, OverflowError, TypeError) as erro:
            raise ValueError(f"{contexto}: {coluna} não cabe em int64.") from erro
    return bloco


def soma_exata(serie):
    """Evita overflow nas somas de valores não negativos."""
    if serie.empty:
        return 0
    if int(serie.max()) * len(serie) <= np.iinfo(np.int64).max:
        return int(serie.sum())
    return sum(int(v) for v in serie)


# 4. Leitura em chunks: não acumular os blocos em uma lista

def processar_arquivo(arquivo, ano, tabelas, chunksize, destino_csv=None):
    colunas = list(pd.read_csv(arquivo, sep=";", encoding="utf-8-sig", nrows=0).columns)
    if colunas != COLUNAS_ESPERADAS:
        raise ValueError(f"{arquivo.name}: esquema ou ordem das colunas inesperados.\n"
                         f"Esperado: {COLUNAS_ESPERADAS}\nEncontrado: {colunas}")
    conhecidos = {
        "CO_NCM": set(tabelas["NCM.csv"]["CO_NCM"]),
        "CO_PAIS": set(tabelas["PAIS.csv"]["CO_PAIS"]),
        "SG_UF_NCM": set(tabelas["UF.csv"]["SG_UF"]),
        "CO_URF": set(tabelas["URF.csv"]["CO_URF"]),
    }
    mapa_sh6 = tabelas["NCM.csv"].set_index("CO_NCM")["CO_SH6"]
    sh6_conhecidos = set(tabelas["NCM_SH.csv"]["CO_SH6"])
    controle = {"arquivo": arquivo.name, "ano": ano, "registros": 0,
                "VL_FOB_USD_nominais": 0, "registros_FOB_zero": 0,
                "bytes_entrada": arquivo.stat().st_size,
                "modificacao_arquivo_UTC": pd.Timestamp(
                    arquivo.stat().st_mtime, unit="s", tz="UTC").isoformat()}
    # Modificação local NÃO é data de extração/publicação do MDIC.
    for chave in conhecidos:
        controle[f"linhas_sem_cadastro_{chave}"] = 0
        controle[f"FOB_sem_cadastro_{chave}"] = 0
    controle["linhas_sem_hierarquia_SH"] = 0
    controle["FOB_sem_hierarquia_SH"] = 0
    mensais = {}

    leitor = pd.read_csv(arquivo, sep=";", encoding="utf-8-sig",
        dtype=TIPOS_LEITURA, chunksize=chunksize, on_bad_lines="error")
    for numero, bloco in enumerate(leitor, start=1):
        bloco = validar_bloco(bloco, ano, f"{arquivo.name}, bloco {numero}")
        controle["registros"] += len(bloco)
        controle["VL_FOB_USD_nominais"] += soma_exata(bloco["VL_FOB"])
        controle["registros_FOB_zero"] += int(bloco["VL_FOB"].eq(0).sum())
        for chave, codigos in conhecidos.items():
            sem = ~bloco[chave].isin(codigos)
            controle[f"linhas_sem_cadastro_{chave}"] += int(sem.sum())
            controle[f"FOB_sem_cadastro_{chave}"] += soma_exata(bloco.loc[sem, "VL_FOB"])
        sem_sh = ~bloco["CO_NCM"].map(mapa_sh6).isin(sh6_conhecidos)
        controle["linhas_sem_hierarquia_SH"] += int(sem_sh.sum())
        controle["FOB_sem_hierarquia_SH"] += soma_exata(bloco.loc[sem_sh, "VL_FOB"])
        for mes, parte in bloco.groupby("CO_MES", sort=False):
            item = mensais.setdefault(mes, {"ano": ano, "mes": mes,
                                           "registros": 0, "VL_FOB_USD_nominais": 0})
            item["registros"] += len(parte)
            item["VL_FOB_USD_nominais"] += soma_exata(parte["VL_FOB"])
        if destino_csv is not None:
            # O cabeçalho é escrito uma única vez no arquivo temporário.
            bloco.to_csv(destino_csv, sep=";", index=False, header=False)
        print(f"  bloco {numero}: {len(bloco):,} registros", flush=True)

    if controle["registros"] == 0:
        raise ValueError(f"{arquivo.name}: arquivo sem registros.")
    controle["meses_presentes"] = ", ".join(sorted(mensais))
    controle["meses_ausentes"] = ", ".join(f"{m:02d}" for m in range(1, 13)
                                         if f"{m:02d}" not in mensais)
    if sum(x["registros"] for x in mensais.values()) != controle["registros"]:
        raise RuntimeError("Divergência entre contagem mensal e anual.")
    if sum(x["VL_FOB_USD_nominais"] for x in mensais.values()) != controle["VL_FOB_USD_nominais"]:
        raise RuntimeError("Divergência entre soma mensal e anual de VL_FOB.")
    return controle, list(mensais.values())


# 5. Execução e gravação segura dos resultados

def executar(args):
    arquivos = conferir_arquivos(args.entrada)
    tabelas, controle_cadastros = carregar_cadastros(args.entrada)
    anuais, mensais, temporarios = [], [], []
    csv_handle = None
    try:
        if not args.sem_exportar:
            args.saida.mkdir(parents=True, exist_ok=True)
        if args.consolidar:
            csv_handle = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8",
                newline="", suffix=".csv", prefix=".exportacoes_", dir=args.saida,
                delete=False)
            temporarios.append(Path(csv_handle.name))
            csv_handle.write(";".join(COLUNAS_ESPERADAS) + "\n")
        for arquivo, ano in zip(arquivos, ANOS):
            print(f"Lendo {arquivo.name}...", flush=True)
            anual, mensal = processar_arquivo(arquivo, ano, tabelas,
                                              args.chunksize, csv_handle)
            anuais.append(anual)
            mensais.extend(mensal)
        if csv_handle is not None:
            csv_handle.close()
        por_ano = pd.DataFrame(anuais)
        por_mes = pd.DataFrame(mensais).sort_values(["ano", "mes"])
        print("\nCONTROLE — meses presentes não comprovam completude:")
        print(por_ano[["ano", "registros", "meses_presentes", "VL_FOB_USD_nominais",
                       "registros_FOB_zero"]].to_string(index=False))
        alertas = [c for c in por_ano.columns
                   if c.startswith("linhas_sem_") and por_ano[c].sum() > 0]
        if alertas:
            print("\nATENÇÃO: correspondências pendentes; registros preservados:")
            print(por_ano[["ano"] + alertas].to_string(index=False))
        if not args.sem_exportar:
            with tempfile.NamedTemporaryFile(suffix=".xlsx", prefix=".controle_",
                                             dir=args.saida, delete=False) as tmp:
                caminho_excel = Path(tmp.name)
            temporarios.append(caminho_excel)
            with pd.ExcelWriter(caminho_excel, engine="openpyxl") as writer:
                por_ano.to_excel(writer, sheet_name="Controle_anual", index=False)
                por_mes.to_excel(writer, sheet_name="Controle_mensal", index=False)
                pd.DataFrame(controle_cadastros).to_excel(
                    writer, sheet_name="Cadastros", index=False)
            os.replace(caminho_excel, args.saida / "controle_leitura_exportacoes.xlsx")
            if args.consolidar:
                os.replace(Path(csv_handle.name), args.saida / "EXP_2019_2026.csv")
            print(f"\nSaídas salvas em: {args.saida}")
        print("\nEtapa 1 concluída. Zeros preservados; nenhuma deduplicação realizada.")
        print("As análises descritivas de H1/H2 estão no notebook 03; conciliação externa e harmonização histórica continuam pendentes.")
        return por_ano, por_mes
    finally:
        if csv_handle is not None and not csv_handle.closed:
            csv_handle.close()
        for caminho in temporarios:
            caminho.unlink(missing_ok=True)


if __name__ == "__main__":
    executar(obter_argumentos())
