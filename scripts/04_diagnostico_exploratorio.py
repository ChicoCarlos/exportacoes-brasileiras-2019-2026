#!/usr/bin/env python3
"""Diagnóstico descritivo integral, sem modificar ou excluir registros.

Requer o script 01 na mesma pasta. Funciona tanto nesta pasta de resultados
quanto em scripts/ do pacote portátil. Usa SQLite temporário para contar
repetições entre blocos, comparando valores completos, sem hashes de linhas.
Saída: diagnostico_exploratorio.xlsx. Nenhum CSV consolidado é gerado.
"""
import argparse
import hashlib
import importlib.util
import platform
import sqlite3
import tempfile
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment

HERE = Path(__file__).resolve().parent
PORTATIL = HERE.name == 'scripts' and (HERE.parent / 'dados' / 'brutos').is_dir()
RAIZ = HERE.parent if PORTATIL else Path.cwd()
SPEC = importlib.util.spec_from_file_location('validacao_exportacoes', HERE / '01_leitura_validacao_exportacoes.py')
VALIDACAO = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDACAO)


def sha256(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1024 * 1024), b''):
            h.update(b)
    return h.hexdigest()


def descrever(x, ano, variavel, unidade):
    """Quantis exatos sobre todos os registros; desvio-padrão com ddof=1."""
    q1, mediana, q3 = np.quantile(x, [.25, .5, .75], method='linear')
    iqr = float(q3 - q1)
    inferior, superior = float(q1 - 1.5 * iqr), float(q3 + 1.5 * iqr)
    return dict(ano=str(ano), variavel=variavel, unidade=unidade, n=len(x),
                soma=sum(int(v) for v in x), minimo=int(x.min()), Q1=float(q1),
                mediana=float(mediana), Q3=float(q3), maximo=int(x.max()),
                desvio_padrao_ddof1=float(np.std(x, ddof=1)) if len(x) > 1 else None,
                zeros=int((x == 0).sum()), abaixo_limite=int((x < inferior).sum()),
                acima_limite=int((x > superior).sum()))


def executar(entrada, saida, chunksize=250_000):
    arquivos = VALIDACAO.conferir_arquivos(entrada)
    manifesto = pd.DataFrame([dict(arquivo=p.name, bytes=p.stat().st_size, sha256=sha256(p))
                              for p in arquivos])
    dimensoes, ausencias, primeiras, estatisticas, extremos, exemplos_dup = [], [], [], [], [], []
    codigos = list(VALIDACAO.TIPOS_CODIGO)
    with tempfile.TemporaryDirectory(prefix='eda_exportacoes_') as pasta:
        for ano, arq in zip(VALIDACAO.ANOS, arquivos):
            db = sqlite3.connect(str(Path(pasta) / 'duplicidades.sqlite'))
            db.execute('PRAGMA journal_mode=OFF')
            db.execute('PRAGMA synchronous=OFF')
            db.execute('PRAGMA cache_size=-32768')
            # Dimensões textuais e medidas inteiras validadas: mesma definição
            # de igualdade de valores usada no DataFrame após conversão.
            db.execute('CREATE TABLE r (d TEXT, q INTEGER, kg INTEGER, f INTEGER, n INTEGER, PRIMARY KEY(d,q,kg,f)) WITHOUT ROWID')
            medidas = {c: [] for c in ['VL_FOB', 'KG_LIQUIDO']}
            quantidades = {}
            faltas = pd.Series(0, index=VALIDACAO.COLUNAS_ESPERADAS, dtype='int64')
            meses, posicao, zeros_fob = set(), 0, 0
            tops = {c: [] for c in medidas}
            for b in pd.read_csv(arq, sep=';', encoding='utf-8-sig', dtype='string',
                                 chunksize=chunksize, on_bad_lines='error'):
                if list(b.columns) != VALIDACAO.COLUNAS_ESPERADAS:
                    raise ValueError(f'Esquema inesperado: {arq.name}')
                faltas += b.isna().sum()
                b = VALIDACAO.validar_bloco(b, ano, arq.name)
                b['arquivo_origem'] = arq.name
                b['registro_no_arquivo'] = np.arange(posicao + 1, posicao + len(b) + 1)
                if posicao == 0:
                    primeiras.append(b.head(5).copy())
                meses.update(b.CO_MES.unique())
                zeros_fob += int(b.VL_FOB.eq(0).sum())
                for c in medidas:
                    medidas[c].append(b[c].to_numpy(copy=True))
                    tops[c].append(b.nlargest(5, c).copy())
                for unidade, g in b.groupby('CO_UNID', sort=False):
                    quantidades.setdefault(unidade, []).append(g.QT_ESTAT.to_numpy(copy=True))
                # Separador seguro: os formatos validados não contêm ';'.
                ds = b[codigos].agg(';'.join, axis=1)
                db.executemany('INSERT INTO r VALUES (?,?,?,?,1) ON CONFLICT(d,q,kg,f) DO UPDATE SET n=n+1',
                               zip(ds, map(int, b.QT_ESTAT), map(int, b.KG_LIQUIDO), map(int, b.VL_FOB)))
                posicao += len(b)
            db.commit()
            n_unicos, total_db = db.execute('SELECT COUNT(*), SUM(n) FROM r').fetchone()
            grupos_d, excedentes_d = db.execute('SELECT COUNT(*), COALESCE(SUM(k-1),0) FROM (SELECT SUM(n) k FROM r GROUP BY d HAVING SUM(n)>1)').fetchone()
            assert total_db == posicao
            for d, q, kg, f, n in db.execute('SELECT d,q,kg,f,n FROM r WHERE n>1 LIMIT 10'):
                exemplos_dup.append(dict(arquivo=arq.name, **dict(zip(codigos, d.split(';'))),
                                         QT_ESTAT=q, KG_LIQUIDO=kg, VL_FOB=f, ocorrencias=n))
            dimensoes.append(dict(ano=str(ano), registros=posicao, colunas=11,
                                   meses=', '.join(sorted(meses)), FOB_zero=zeros_fob,
                                   linhas_repetidas_excedentes=posicao-n_unicos,
                                   grupos_dimensoes_repetidas=grupos_d,
                                   excedentes_dimensoes=excedentes_d))
            for c in faltas.index:
                ausencias.append(dict(ano=str(ano), variavel=c, ausentes=int(faltas[c]),
                                      tipo_leitura='string', tipo_validado='int64' if c in VALIDACAO.MEDIDAS else 'string'))
            for c, partes in medidas.items():
                x = np.concatenate(partes)
                estatisticas.append(descrever(x, ano, c, 'USD nominal FOB' if c=='VL_FOB' else 'kg'))
                t = pd.concat(tops[c], ignore_index=True).nlargest(5, c).copy()
                t.insert(0, 'criterio', c)
                extremos.append(t)
            for unidade, partes in sorted(quantidades.items()):
                estatisticas.append(descrever(np.concatenate(partes), ano, 'QT_ESTAT', unidade))
            db.close()
            (Path(pasta) / 'duplicidades.sqlite').unlink()
            print(f'{ano}: {posicao:,} registros; duplicatas excedentes={posicao-n_unicos:,}; ausências={int(faltas.sum())}', flush=True)
    for linha in manifesto.itertuples(index=False):
        if sha256(entrada / linha.arquivo) != linha.sha256:
            raise RuntimeError(f'Entrada alterada: {linha.arquivo}')
    notas = pd.DataFrame([
        ('Universo', 'Todos os registros dos oito CSVs anuais; sem amostragem. Cada ano utiliza todos os seus meses disponíveis. Estatísticas por registro, não por empresa/transação.'),
        ('Duplicatas', 'Comparação integral dos oito códigos textuais e das três medidas inteiras validadas, inclusive entre blocos; SQLite sem hashes. Excedentes = soma das ocorrências além da primeira. Nenhuma exclusão.'),
        ('Dimensões repetidas', 'Oito dimensões: CO_ANO, CO_MES, CO_NCM, CO_UNID, CO_PAIS, SG_UF_NCM, CO_VIA, CO_URF. Repetição exige investigação; não autoriza deduplicação.'),
        ('Estatística', 'Quartis exatos: numpy.quantile method=linear; desvio-padrão ddof=1. Quantidades apenas por código de unidade, sem média global entre unidades diferentes.'),
        ('Extremos', 'Limites de Tukey = Q1 - 1,5 IQR e Q3 + 1,5 IQR, estritamente fora; sinalizadores descritivos, não testes nem identificação de erros. IQR=0 é possível. Sem remoção/winsorização.'),
        ('Quantidades', 'Mesmo CO_UNID não torna produtos homogêneos; estatísticas por unidade são diagnósticos de registros, não uma cesta física homogênea.'),
        ('Tipos e qualidade', 'Campos ausentes, formatos inválidos, negativos ou anos/meses divergentes interrompem a execução pela função validar_bloco do script 01. Sucesso não certifica verdade econômica ou completude externa.'),
        ('Fonte', 'CSVs fornecidos; extração e versões históricas não informadas. Hash antes/depois; não houve conciliação externa.'),
        ('Planilha', 'Quantis, somas, contagens, desvio-padrão e extremos importados do processamento integral em Python. Média, IQR e limites usam fórmulas sobre essas estatísticas; não há microdados completos no Excel.'),
    ], columns=['tema','regra'])
    stats = pd.DataFrame(estatisticas)
    for c in ['media','IQR','limite_inferior','limite_superior']:
        stats[c] = None
    ambiente = pd.DataFrame([('Python',platform.python_version()),('pandas',pd.__version__),
        ('numpy',np.__version__),('openpyxl',openpyxl.__version__),('SQLite',sqlite3.sqlite_version),
        ('chunksize',str(chunksize)),('execucao_UTC',datetime.now(timezone.utc).isoformat())], columns=['item','valor'])
    tabelas = {'Notas':notas, 'Dimensoes':pd.DataFrame(dimensoes), 'Tipos_ausencias':pd.DataFrame(ausencias),
        'Primeiras_linhas':pd.concat(primeiras, ignore_index=True), 'Descritiva':stats,
        'Maiores_registros':pd.concat(extremos, ignore_index=True),
        'Exemplos_duplicatas':pd.DataFrame(exemplos_dup, columns=['arquivo']+codigos+VALIDACAO.MEDIDAS+['ocorrencias']),
        'Arquivos':manifesto, 'Ambiente':ambiente}
    saida.mkdir(parents=True, exist_ok=True)
    destino = saida / 'diagnostico_exploratorio.xlsx'
    with tempfile.NamedTemporaryFile(suffix='.xlsx', dir=saida, delete=False) as f:
        temporario = Path(f.name)
    try:
        with pd.ExcelWriter(temporario, engine='openpyxl') as w:
            for nome, d in tabelas.items():
                d.to_excel(w, sheet_name=nome, index=False)
            ws = w.book['Descritiva']
            for r in range(2, len(stats)+2):
                # A:ano B:variável C:unidade D:n E:soma F:min G:Q1 H:med I:Q3
                # J:max K:dp L:zeros M:abaixo N:acima O:média P:IQR Q:inf R:sup
                for col, formula in [(15,f'=E{r}/D{r}'),(16,f'=I{r}-G{r}'),
                    (17,f'=G{r}-1.5*P{r}'),(18,f'=I{r}+1.5*P{r}')]:
                    ws.cell(r,col,formula)
            for ws in w.book:
                ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
                for c in ws[1]:
                    c.font=Font(name='Arial',bold=True,color='FFFFFF')
                    c.fill=PatternFill('solid',fgColor='17365D')
                    c.alignment=Alignment(wrap_text=True)
                    ws.column_dimensions[c.column_letter].width=65 if c.value in ['regra','sha256'] else 23
                for row in ws.iter_rows(min_row=2):
                    for c in row:
                        c.font=Font(name='Arial',size=10)
                        c.alignment=Alignment(vertical='top',wrap_text=True)
                        if c.data_type=='f' or isinstance(c.value,float): c.number_format='#,##0.00'
                        elif isinstance(c.value,int): c.number_format='#,##0'
        temporario.replace(destino)
    finally:
        temporario.unlink(missing_ok=True)
    print(f'Salvo: {destino}',flush=True)
    return tabelas


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--entrada',type=Path,default=RAIZ/'dados/brutos' if PORTATIL else Path('uploads'))
    p.add_argument('--saida',type=Path,default=RAIZ/'resultados' if PORTATIL else HERE)
    p.add_argument('--chunksize',type=int,default=250_000)
    a=p.parse_args()
    if a.chunksize<1: p.error('--chunksize deve ser positivo')
    if a.entrada.resolve()==a.saida.resolve(): p.error('Entrada e saída devem ser pastas distintas')
    executar(a.entrada,a.saida,a.chunksize)
