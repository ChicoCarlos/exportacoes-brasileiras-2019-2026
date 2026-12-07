# Exportações brasileiras — 2019–2026

**Evolução do valor FOB, países de destino e categorias de produtos (H1/H2).** Projeto descritivo e exploratório com arquivos declarados como MDIC/Comex Stat. O ZIP contém dados, código, notebooks executados, tabelas e os sete conjuntos de gráficos, dentro desta única pasta.

## Autoria e documentos para revisão

**Autor humano confirmado:** Francisco Carlos Lourenço da S. Almeida.  
**Afiliação informada:** Curso de Pós-graduação em Ciência de Dados e IA — Pontifícia Universidade Católica do Rio de Janeiro (PUC-Rio). O vínculo discente não implica endosso institucional.  
**Assistência de IA:** Academia Co-scientist, no apoio à programação, à análise, à organização do projeto e à preparação da minuta do artigo; não identificado como autor acadêmico.

A revisão final, a aprovação do conteúdo e a responsabilidade acadêmica cabem ao autor humano. Os documentos abaixo foram preparados para revisão; não foram submetidos ou publicados e não têm endereço público atribuído:

- [Apresentação do projeto para colaboração](documentacao/apresentacao_colaboracao_exportacoes.md).
- [Minuta inicial do artigo](documentacao/artigo_exportacoes_minuta.md), com resultados conferidos nas planilhas e pendências científicas/editoriais explícitas.

A minuta ainda exige revisão bibliográfica temática, conciliação dos dados com a fonte e validação histórica dos produtos antes de conclusões definitivas ou submissão. Não há outros autores humanos confirmados; futuras contribuições e eventual coautoria deverão ser discutidas e documentadas.

## Comece por aqui — VS Code

1. Extraia o ZIP. **Não abra nem execute os arquivos de dentro do ZIP.**
2. No VS Code, use **Arquivo → Abrir Pasta** e selecione `exportacoes-brasileiras-2019-2026`.
3. Instale Python 3.12 ou superior e as extensões **Python** (`ms-python.python`) e **Jupyter** (`ms-toolsai.jupyter`) da Microsoft. A montagem foi testada com Python 3.14; as versões usadas ficam registradas nos notebooks e nas planilhas.
4. Prepare um ambiente virtual conforme seu sistema, no terminal do VS Code.

### Windows — PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe executar.py --verificar
```

Os comandos usam diretamente o Python do ambiente; não é necessário liberar scripts de ativação do PowerShell. Confira se o Python selecionado tem versão 3.12 ou superior.

### Linux ou macOS

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python executar.py --verificar
```

A instalação requer acesso à internet. A análise, depois das dependências instaladas, usa os CSVs incluídos e não faz downloads.

5. Abra `notebooks/03_analise_exportacoes_h1_h2.ipynb`. No seletor de kernel, escolha o Python de `.venv`. Os resultados já estão visíveis; para reproduzir, use **Reiniciar kernel e executar tudo**. A leitura de 12 milhões de registros pode levar alguns minutos.

## Estrutura da pasta

```text
exportacoes-brasileiras-2019-2026/
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── executar.py
├── scripts/
│   ├── 01_leitura_validacao_exportacoes.py
│   └── 04_diagnostico_exploratorio.py
├── notebooks/
│   ├── 02_investigacao_correspondencia_sh.ipynb
│   └── 03_analise_exportacoes_h1_h2.ipynb
├── dados/
│   └── brutos/                     # 8 arquivos anuais + 7 cadastros
├── documentacao/
│   ├── projeto_perguntas_objetivos.md
│   ├── apresentacao_colaboracao_exportacoes.md
│   └── artigo_exportacoes_minuta.md
└── resultados/
    ├── controle_leitura_exportacoes.xlsx
    ├── investigacao_correspondencia_sh.xlsx
    ├── analise_exportacoes_h1_h2.xlsx
    ├── diagnostico_exploratorio.xlsx
    └── exp_01_...png até exp_07_...png
```

Os caminhos foram adaptados para esta estrutura. Os notebooks localizam a raiz quando executados na pasta principal ou em uma subpasta. O script de validação e o lançador usam a localização dos próprios arquivos; não dependem do caminho do chat nem do nome de usuário do computador. Não renomeie isoladamente as subpastas sem atualizar a configuração.

## Como executar pelo terminal

No Windows, use `.\.venv\Scripts\python.exe` conforme os exemplos abaixo; no Linux/macOS, troque por `./.venv/bin/python`.

```powershell
# Verificar apenas a presença dos arquivos e das dependências
.\.venv\Scripts\python.exe executar.py --verificar

# Reproduzir a análise e os sete conjuntos de gráficos
.\.venv\Scripts\python.exe executar.py --etapa analise

# Reproduzir validação, investigação SH, análise H1/H2 e diagnóstico exploratório
.\.venv\Scripts\python.exe executar.py --etapa todas
```

Também existem `--etapa validacao`, `--etapa correspondencia` e `--etapa exploracao`. A etapa `exploracao` executa `scripts/04_diagnostico_exploratorio.py` e gera `resultados/diagnostico_exploratorio.xlsx`, com dimensões, tipos, ausências, primeiras linhas, duplicidades entre blocos, quartis exatos, dispersão e extremos. Usa SQLite temporário (biblioteca padrão do Python), sem alterar ou excluir registros. Pode precisar de espaço temporário em disco e levar alguns minutos. As quantidades são descritas por código de unidade, sem uma média global que misture unidades. Cada notebook roda em um kernel novo com o mesmo Python do lançador. O notebook 03 é autocontido: não precisa de variáveis de uma execução anterior do notebook 02. Não mova ou altere os CSVs enquanto uma etapa estiver rodando.

A execução substitui os resultados das etapas escolhidas e atualiza as saídas nos notebooks. Faça commit das alterações que quiser preservar antes de reexecutar. O limite padrão é de 1.800 segundos **por célula**; em computador mais lento, aumente com `--timeout 3600`.

**Planilhas:** as cópias incluídas no ZIP foram recalculadas e verificadas. A geração por Python mantém as fórmulas, mas não calcula seus valores armazenados: após uma nova execução, abra os `.xlsx` no Excel ou no LibreOffice e salve-os para recalcular. Os gráficos e a interpretação são calculados em Python, sem depender do Excel.

## Onde está o código dos PNGs?

No arquivo `notebooks/03_analise_exportacoes_h1_h2.ipynb`, na seção **4. Convenções das figuras**, a partir de **BLOCO 6 — estilo e exportação das figuras**. Os trechos seguintes estão comentados como `FIGURA 1` até `FIGURA 7`.

| Arquivo em `resultados/` | Conteúdo |
|---|---|
| `exp_01_evolucao.png` | Série mensal e barras dos totais disponíveis; 2026 parcial destacado |
| `exp_02_comparacao_anos.png` | Acumulados equivalentes e variações interanuais |
| `exp_03_destinos.png` | Participação dos destinos líderes e trajetórias dos líderes de 2019 |
| `exp_04_concentracao_destinos.png` | CR5, CR10 e HHI dos destinos |
| `exp_05_produtos.png` | Principais SH2/SH4 e evolução das participações |
| `exp_06_composicao_produtos.png` | Mapa de calor das participações dos dez SH4 selecionados |
| `exp_07_contribuicoes_2020.png` | Contribuições dos SH4 para a variação 2020 contra 2019 |

A função `salvar(...)` define o destino e a exportação. Para ajustar títulos, cores, legendas ou resolução, edite o bloco correspondente e reexecute as células necessárias. Não há outra cópia oculta da lógica gráfica em `executar.py`: ele executa o notebook.

## Dados incluídos e publicação no GitHub

O ZIP contém **15 CSVs**, aproximadamente 820 MB antes da compressão:

- `EXP_2019.csv` a `EXP_2026.csv`;
- `NCM.csv`, `NCM_SH.csv`, `PAIS.csv`, `PAIS_BLOCO.csv`, `UF.csv`, `UF_MUN.csv` e `URF.csv`.

Os arquivos são cópias byte a byte dos recebidos; não foram corrigidos, filtrados ou regravados. Os códigos são lidos como texto para preservar zeros à esquerda; separador `;`; exportações em UTF-8 e cadastros em cp1252. Os hashes das entradas usadas em cada notebook estão nas abas `Arquivos` das respectivas planilhas.

**O ZIP é completo para uso local; o repositório GitHub será leve.** O `.gitignore` exclui os CSVs em `dados/brutos/`, o ambiente virtual, temporários e arquivos ZIP. Alguns CSVs anuais ultrapassam o limite usual de 100 MiB por arquivo do GitHub. **Não remova essa proteção e não use `git add -f` para os dados.** Os cadastros também ficam fora do versionamento para manter o conjunto bruto separado. Os notebooks executados, os gráficos, as planilhas agregadas e o código podem ser versionados.

### Publicar pelo VS Code

1. Instale o Git, caso ainda não esteja disponível, e entre na sua conta GitHub no VS Code.
2. Abra **Controle do Código-Fonte → Inicializar Repositório** na pasta deste projeto.
3. Confira as alterações: os 15 CSVs e `.venv/` **não** devem aparecer entre os arquivos que serão enviados. Revise também os resultados antes de torná-los públicos.
4. Faça o primeiro commit e escolha **Publicar no GitHub**; defina se o repositório será público ou privado.
5. Não envie o ZIP completo ao repositório. Guarde-o como cópia local ou compartilhe-o separadamente por um serviço adequado ao seu tamanho.

Quem clonar apenas o GitHub precisará obter os CSVs e colocá-los em `dados/brutos/`. A fonte declarada é a [base bruta do MDIC/Comex Stat](https://www.gov.br/mdic/pt-br/assuntos/comercio-exterior/estatisticas/base-de-dados-bruta). Uma nova extração pode divergir do conjunto deste ZIP; compare os hashes e registre sua data de obtenção. **As datas originais de extração e as versões históricas dos cadastros deste conjunto não foram informadas.** Este pacote não substitui essa verificação nem fornece um download automático do mesmo recorte.

O código de autoria deste projeto está sob a licença MIT; consulte [LICENSE](LICENSE). Essa licença não se estende automaticamente aos dados ou a outros materiais de terceiros. Os CSVs brutos não são distribuídos pelo GitHub; antes de republicar resultados ou materiais derivados, confira as condições aplicáveis à fonte.

## Usar no Google Colab

A forma mais simples é colocar a **pasta extraída inteira** no Google Drive. Monte o Drive em uma sessão do Colab e defina a raiz do projeto conforme o local escolhido por você:

```python
from google.colab import drive
from pathlib import Path
import os
import sys
import subprocess

drive.mount('/content/drive')
# Exemplo: substitua pelo local real da SUA pasta extraída no Drive.
raiz = Path('/content/drive/MyDrive/exportacoes-brasileiras-2019-2026')
os.chdir(raiz)
subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], check=True)
subprocess.run([sys.executable, 'executar.py', '--etapa', 'analise'], check=True)
```

Esta célula é opcional e exclusiva da sua sessão Colab; não é necessária no VS Code. Reinicie o ambiente se o Colab solicitar após a instalação de dependências. O processamento de grandes CSVs diretamente no Drive pode ser mais lento. Abrir apenas o notebook pelo GitHub no Colab **não** disponibiliza automaticamente os dados brutos.

## Escopo científico e limitações

- H1: concentração por destino; H2: concentração/composição por produto. Não inclui câmbio, Ibovespa, modelos de Markov ou inferência causal.
- Medida financeira: **US$ FOB nominais**, não volume físico nem preços constantes.
- 2019–2025 têm os 12 meses presentes; 2026 tem janeiro–novembro. As comparações anuais e os subperíodos usam janeiro–novembro em todos os anos. A comparação 2020 × 2019 usa os 12 meses dos dois anos.
- A presença dos meses não certifica completude. **Não houve conciliação externa dos totais com o MDIC.**
- SH2 e SH4 são derivados de prefixos NCM. Os sete registros com pendência SH6 foram preservados; **não há harmonização histórica certificada nem validação de todas as descrições datadas**.
- Registros com FOB zero permanecem na base; não há deduplicação automática ou imputação.
- CR5/CR10 são somas das maiores participações; HHI é a soma dos quadrados na escala 0–1, sem limiares concorrenciais arbitrários.
- Os subperíodos têm 44 meses cada, com participações calculadas por razões de somas. Diferenças não identificam efeitos de governo ou da pandemia.
- A etapa dos sete conjuntos gráficos está concluída. As ressalvas de fonte, completude e classificação permanecem antes de conclusões definitivas ou publicação.

O documento `documentacao/projeto_perguntas_objetivos.md` reúne o plano de pesquisa e as seções 2 a 5 (dicionário, ambiente, análise exploratória e pré-processamento). O notebook 03 contém a implementação e os resultados H1/H2; o script 04 e sua planilha complementam o diagnóstico de qualidade e a estatística descritiva por registro. Nem todos os aprofundamentos previstos no plano, como cruzamentos país–produto, foram implementados no MVP gráfico.
