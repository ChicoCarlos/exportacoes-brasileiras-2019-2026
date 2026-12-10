#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Obtém a versão exata dos 15 CSVs, sem login ou credenciais do autor.

Não sobrescreve um CSV existente que divirja do manifesto: nesse caso,
interrompe e pede que o usuário preserve e investigue sua cópia.
"""
from pathlib import Path
from html.parser import HTMLParser
import argparse
import hashlib
import tempfile
import zipfile
import requests

ID_DADOS = "1UFHn5msYsW6T8n0LjlUxy-6PixzuwPfB"
ZIP_BYTES = 175155971
ZIP_SHA256 = "ea0302ec73f7f821ac565d57e93bb2ea5fdc2b4802fd7d9266d1e6b37d2aa9fc"
ESPERADOS = {'EXP_2019.csv': {'bytes': 92714771, 'sha256': '39639a8bfa52255f93524697f285cd7cb1cfaf525ac2932ef1b73ce5b2f2f0cc'}, 'EXP_2020.csv': {'bytes': 89392892, 'sha256': 'a2f0a398b84874d46ca8040f054c588cabf3afe815422552c5358dfe238625aa'}, 'EXP_2021.csv': {'bytes': 98548263, 'sha256': 'b8842af7f32cef5104eb24ce9c54b84f0815e428657db408bfd025850a76e15b'}, 'EXP_2022.csv': {'bytes': 99641309, 'sha256': '2d5148d6afb2749a4eb1f11807242d85166d186b4aa82b19b49a9e6c0256f8ea'}, 'EXP_2023.csv': {'bytes': 103932897, 'sha256': '3bfaeb2751ded80c4387ad2d4964f8fb7e4529c45810777d77a48a466e9c6b36'}, 'EXP_2024.csv': {'bytes': 106702953, 'sha256': '9dcddfcb2089709c6e738f4a7fd1e529e66f1ceae8c66dcc1550884277548b78'}, 'EXP_2025.csv': {'bytes': 113715007, 'sha256': '34571d3fb125db0423f4a0785e7b40c26c815a90ccfa9783e457a1c34a96b96c'}, 'EXP_2026.csv': {'bytes': 103955700, 'sha256': 'd2d85b7196078c27f7897aa31ea9e251fc6ef02a7f8ae5d64aa7760de577f4aa'}, 'NCM.csv': {'bytes': 3356530, 'sha256': '60522fb9a169fab8e8d249efee28bf3439327edefff81e326c3a0307524e65dd'}, 'NCM_SH.csv': {'bytes': 7675822, 'sha256': 'cd1758b2917ff24fde5fd892208765ae150098cfe1c7868fd82ab8354549e116'}, 'PAIS.csv': {'bytes': 17404, 'sha256': 'da1c1aab0061173d4b5c8f51f79dd9c1083259b1a9ab17b818127d6be3eda07d'}, 'PAIS_BLOCO.csv': {'bytes': 23934, 'sha256': 'af9a50fd32c48803671047e887f9c390e0c00fb7efc870ad33bdf212f8b5310b'}, 'UF.csv': {'bytes': 1496, 'sha256': '96343d4452910dd000bdaa20e1392570ef9f81d28bb6e08b9720e916e68059fb'}, 'UF_MUN.csv': {'bytes': 251928, 'sha256': 'ab52a673f830d2aec37a10069d8143b8ee947897686bfddc1dfc4009e8fc2ad6'}, 'URF.csv': {'bytes': 10714, 'sha256': 'b4c66e9ee6107468b15b38f6060b6ccba9970a939b37ecfdf926aa5878a038b9'}}

def sha256_local(caminho):
    h = hashlib.sha256()
    with caminho.open("rb") as f:
        for bloco in iter(lambda: f.read(1024 * 1024), b""):
            h.update(bloco)
    return h.hexdigest()

class FormularioDownloadDrive(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ativo = False
        self.acao = None
        self.campos = {}

    def handle_starttag(self, tag, attrs):
        atributos = dict(attrs)
        if tag == "form" and atributos.get("id") == "download-form":
            self.ativo = True
            self.acao = atributos.get("action")
        elif self.ativo and tag == "input" and atributos.get("name"):
            self.campos[atributos["name"]] = atributos.get("value", "")

    def handle_endtag(self, tag):
        if tag == "form":
            self.ativo = False

def baixar_zip_dados(destino):
    parcial = destino.with_suffix(".zip.part")
    try:
        with requests.Session() as sessao:
            resposta = sessao.get(
                "https://drive.google.com/uc",
                params={"export": "download", "id": ID_DADOS},
                stream=True, timeout=(30, 120)
            )
            try:
                resposta.raise_for_status()
                if "text/html" in resposta.headers.get("Content-Type", "").lower():
                    formulario = FormularioDownloadDrive()
                    formulario.feed(resposta.text)
                    resposta.close()
                    if (formulario.acao != "https://drive.usercontent.google.com/download"
                            or formulario.campos.get("id") != ID_DADOS):
                        raise RuntimeError(
                            "O Drive não disponibilizou o formulário público de download. "
                            "Verifique a disponibilidade do link, as permissões e possíveis cotas. "
                            "Não são necessárias credenciais do autor."
                        )
                    resposta = sessao.get(
                        formulario.acao, params=formulario.campos,
                        stream=True, timeout=(30, 120)
                    )
                    resposta.raise_for_status()
                if "text/html" in resposta.headers.get("Content-Type", "").lower():
                    raise RuntimeError("O Drive retornou uma página em vez do ZIP; verifique acesso ou cota.")
                h = hashlib.sha256()
                recebidos = 0
                proximo_aviso = 50_000_000
                with parcial.open("wb") as f:
                    for bloco in resposta.iter_content(1024 * 1024):
                        if not bloco:
                            continue
                        if recebidos == 0 and not bloco.startswith(b"PK"):
                            raise RuntimeError("O conteúdo recebido não é um arquivo ZIP.")
                        recebidos += len(bloco)
                        if recebidos > ZIP_BYTES:
                            raise RuntimeError("O download excedeu o tamanho esperado da versão fixada.")
                        f.write(bloco)
                        h.update(bloco)
                        if recebidos >= proximo_aviso:
                            print(f"Download: {recebidos / 1e6:.0f} / {ZIP_BYTES / 1e6:.0f} MB")
                            proximo_aviso += 50_000_000
                if recebidos != ZIP_BYTES or h.hexdigest() != ZIP_SHA256:
                    raise RuntimeError("Tamanho ou SHA-256 do ZIP divergente. Não prossiga com dados diferentes.")
                parcial.replace(destino)
            finally:
                resposta.close()
    except requests.RequestException as erro:
        raise RuntimeError(
            "Falha de rede no download. Confira a conexão e execute esta célula novamente."
        ) from erro
    finally:
        parcial.unlink(missing_ok=True)

def garantir_dados(destino, cache):
    destino = Path(destino).resolve()
    cache = Path(cache).resolve()
    if cache == destino:
        raise ValueError("Use pastas distintas para dados e cache.")
    faltantes = []
    for nome, esperado in ESPERADOS.items():
        arquivo = destino / nome
        if not arquivo.exists():
            faltantes.append(nome)
        elif (not arquivo.is_file() or arquivo.stat().st_size != esperado["bytes"]
              or sha256_local(arquivo) != esperado["sha256"]):
            raise RuntimeError(
                f"Arquivo existente diferente da versão fixada: {arquivo}. "
                "Ele não foi sobrescrito. Preserve sua cópia e confira o manifesto antes de continuar."
            )
    if not faltantes:
        print("Entradas: 15 de 15 CSVs já disponíveis; hashes confirmados. Download dispensado.", flush=True)
        return
    destino.mkdir(parents=True, exist_ok=True)
    cache.mkdir(parents=True, exist_ok=True)
    pacote_local = cache / "dados_exportacoes_2019_2026.zip"
    if (pacote_local.is_file() and pacote_local.stat().st_size == ZIP_BYTES
            and sha256_local(pacote_local) == ZIP_SHA256):
        print("ZIP em cache conferido; sem novo download.", flush=True)
    else:
        print("Obtendo os CSVs originais pelo link público; não são necessárias credenciais.", flush=True)
        baixar_zip_dados(pacote_local)
    with zipfile.ZipFile(pacote_local) as pacote:
        caminhos = [f"dados/brutos/{nome}" for nome in ESPERADOS]
        if len(pacote.namelist()) != len(caminhos) or set(pacote.namelist()) != set(caminhos):
            raise RuntimeError("Conteúdo inesperado no ZIP fixado.")
        for nome in faltantes:
            esperado = ESPERADOS[nome]
            caminho = f"dados/brutos/{nome}"
            if pacote.getinfo(caminho).file_size != esperado["bytes"]:
                raise RuntimeError(f"Tamanho divergente no ZIP: {nome}")
            temporario = None
            try:
                with tempfile.NamedTemporaryFile(dir=cache, suffix=".part", delete=False) as saida:
                    temporario = Path(saida.name)
                    h = hashlib.sha256()
                    recebidos = 0
                    with pacote.open(caminho) as entrada:
                        for bloco in iter(lambda: entrada.read(1024 * 1024), b""):
                            recebidos += len(bloco)
                            if recebidos > esperado["bytes"]:
                                raise RuntimeError(f"Conteúdo maior que o esperado: {nome}")
                            h.update(bloco)
                            saida.write(bloco)
                if recebidos != esperado["bytes"] or h.hexdigest() != esperado["sha256"]:
                    raise RuntimeError(f"Integridade divergente: {nome}")
                # O modo exclusivo impede sobrescrever outro arquivo criado durante o download.
                with (destino / nome).open("xb") as saida, temporario.open("rb") as entrada:
                    for bloco in iter(lambda: entrada.read(1024 * 1024), b""):
                        saida.write(bloco)
            finally:
                if temporario is not None:
                    temporario.unlink(missing_ok=True)
    for nome, esperado in ESPERADOS.items():
        assert sha256_local(destino / nome) == esperado["sha256"], nome
    print("Entradas: 15 de 15 CSVs disponíveis e conferidos por SHA-256.", flush=True)
    print("Os CSVs já existentes e corretos foram preservados.", flush=True)


def main():
    raiz = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--destino", type=Path, default=raiz / "dados" / "brutos")
    parser.add_argument("--cache", type=Path, default=raiz / ".cache_exportacoes")
    args = parser.parse_args()
    try:
        garantir_dados(args.destino, args.cache)
    except (RuntimeError, ValueError, OSError, zipfile.BadZipFile) as erro:
        parser.exit(1, f"Não foi possível preparar os dados: {erro}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
