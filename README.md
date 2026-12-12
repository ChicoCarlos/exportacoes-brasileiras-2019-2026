# Exportações brasileiras — 2019–2026

**Evolução do valor FOB, concentração dos destinos e composição dos produtos.** Projeto descritivo e exploratório baseado em arquivos de exportações de mercadorias cuja origem declarada é o MDIC/Comex Stat.

**Autor:** Francisco Carlos Lourenço da Silva Almeida · Pós-graduação em Ciência de Dados e IA — PUC-Rio. O vínculo discente não implica endosso institucional.

## Comece por aqui

| O que você deseja fazer | Onde acessar |
|---|---|
| Acompanhar e executar a análise principal | [Abrir o notebook compartilhado no Google Colab](https://colab.research.google.com/drive/1An_6jb56Psbfb0zoovOJiiv324z6I42J) |
| Consultar a cópia versionada do notebook | [exportacoes_colab_comentado.ipynb](exportacoes_colab_comentado.ipynb) |
| Executar a cópia do GitHub no Colab | [Abrir pelo GitHub](https://colab.research.google.com/github/ChicoCarlos/exportacoes-brasileiras-2019-2026/blob/master/exportacoes_colab_comentado.ipynb) |
| Ler o contexto, o dicionário e os procedimentos extensos | [projeto_perguntas_objetivos.md](documentacao/projeto_perguntas_objetivos.md) |
| Reproduzir também validação, investigação SH e diagnóstico completo | Consulte **Execução local**, abaixo. |

**Os dados não precisam ser colocados manualmente no Drive do avaliador.** O notebook principal e o lançador local obtêm automaticamente a mesma versão dos 15 CSVs por um link público, sem credenciais do autor.

O GitHub hospeda os arquivos; a execução ocorre no Colab ou em um ambiente Python local. O arquivo do Drive e o arquivo versionado no GitHub são cópias independentes: editar um não atualiza o outro.

## 1. Problema e perguntas

O projeto descreve como se distribui e evolui o valor FOB das exportações brasileiras entre destinos e categorias de produtos, de 2019 ao último mês presente de 2026.

- **H1 — Destinos:** qual parcela do valor exportado se concentra nos principais destinos e como essa concentração e suas participações evoluem entre 2019 e 2026, inclusive nos subperíodos 2019–2022 e 2023–2026?
- **H2 — Produtos:** quais categorias concentram o valor exportado, como suas participações mudaram em 2020 frente a 2019 e como evoluíram nos anos seguintes até o corte disponível de 2026?

Cada linha original é um registro estatístico publicado, não necessariamente uma empresa ou transação individual. A medida central é `VL_FOB`, em dólares dos Estados Unidos correntes. A análise não estima efeitos causais de governos ou da pandemia.

## 2. Executar no Google Colab

1. Abra um dos links do Colab indicados acima.
2. Inicie uma sessão nova e execute as **oito seções na ordem**, célula por célula ou por **Ambiente de execução → Executar tudo**.
3. Aguarde o download e a conferência dos dados. Não é necessário montar o Drive, criar atalhos, enviar CSVs à sessão ou editar caminhos.
4. Confira as tabelas, o resumo calculado e os sete gráficos. Na seção 8, permita o download do ZIP de resultados, se o navegador solicitar.
5. Salve o notebook com as saídas e guarde uma cópia `.ipynb` executada.

São necessários internet e recursos suficientes para os dados e o processamento. O armazenamento da sessão é temporário: os arquivos gerados desaparecem quando o ambiente é excluído. A conta eventualmente exigida pelo próprio serviço Colab é a do usuário executor, não a conta do autor do projeto.

**Escopo do notebook principal:** cálculos H1/H2, sete gráficos, tabelas, planilha e resumo JSON. O diagnóstico integral de registros e duplicidades do projeto está no fluxo complementar local; não é reexecutado integralmente por esse notebook.

## 3. Dados utilizados e obtenção automática

[Baixar o ZIP da versão utilizada](https://drive.google.com/file/d/1UFHn5msYsW6T8n0LjlUxy-6PixzuwPfB/view?usp=sharing)

| Identificação | Informação |
|---|---|
| Arquivos anuais | `EXP_2019.csv` a `EXP_2026.csv` — oito arquivos |
| Cadastros | `NCM.csv`, `NCM_SH.csv`, `PAIS.csv`, `PAIS_BLOCO.csv`, `UF.csv`, `UF_MUN.csv`, `URF.csv` |
| Tamanho do ZIP | **175.155.971 bytes**, aproximadamente 175,16 MB |
| Fonte original declarada | MDIC/SECEX — [Comex Stat](https://comexstat.mdic.gov.br/pt/geral) |
| Data original de extração | Não informada; a data de upload não a substitui. |
| Cobertura presente | Janeiro–dezembro em 2019–2025; janeiro–novembro em 2026. |
| Formato | Separador `;`; exportações em `utf-8-sig`, cadastros em `cp1252`. |

**SHA-256 do ZIP:**

```text
ea0302ec73f7f821ac565d57e93bb2ea5fdc2b4802fd7d9266d1e6b37d2aa9fc
```

O código trata a confirmação do Drive para arquivos grandes e confere tamanho e SHA-256 do ZIP e dos 15 CSVs. Não substitui os dados por uma nova extração do portal. Se o download estiver bloqueado, exceder uma cota ou apresentar divergência de integridade, a execução informa a falha em vez de utilizar outra base silenciosamente.

No fluxo local, arquivos existentes corretos são reutilizados. Um CSV já existente e diferente da versão fixada **não é sobrescrito**: o processo para para que a divergência seja investigada. O cache de download fica em `.cache_exportacoes/`, fora do versionamento.

Hashes identificam a versão reproduzida e sua preservação; não certificam autenticidade externa, completude econômica ou licença de redistribuição. Essas condições precisam ser verificadas junto à fonte. Não se presume que a licença do código se aplique aos dados.

## 4. Execução local a partir do GitHub

Clone este repositório ou use **Code → Download ZIP** e extraia o conteúdo. Abra a pasta extraída no VS Code ou em outro terminal. **Não execute de dentro do ZIP.**

É necessário Python **3.12 ou superior**. Para abrir notebooks no VS Code, utilize as extensões Python e Jupyter. Reserve espaço para aproximadamente 1 GB de dados e ZIP, além do ambiente Python, resultados e arquivos temporários do diagnóstico.

### Windows — PowerShell

Execute na raiz do projeto:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe executar.py --etapa analise
```

Os comandos usam diretamente o Python do ambiente virtual, sem exigir a ativação de scripts do PowerShell.

### Linux ou macOS

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python executar.py --etapa analise
```

O lançador baixa/confere os CSVs em `dados/brutos/` e executa a análise original. Com dependências instaladas e todos os CSVs corretos disponíveis, não é necessário novo download. As faixas de `requirements.txt` indicam compatibilidade; as versões efetivas ficam registradas nas saídas e planilhas, não se promete um ambiente idêntico em toda instalação futura.

### Comandos disponíveis

Nos exemplos abaixo, use o Python de `.venv` mostrado para o seu sistema:

| Comando | Comportamento |
|---|---|
| `python executar.py --verificar` | Confere somente presença dos arquivos e das bibliotecas; não baixa dados nem substitui a conferência de hashes. |
| `python executar.py --baixar-dados` | Obtém/confere os 15 CSVs e encerra sem executar a análise. |
| `python executar.py --etapa analise` | Obtém/confere dados e reproduz H1/H2 e os sete gráficos. |
| `python executar.py --etapa todas` | Obtém/confere dados e executa validação, investigação SH, análise e diagnóstico exploratório. |

Também existem as etapas individuais `validacao`, `correspondencia` e `exploracao`. Para abrir diretamente os notebooks de `notebooks/`, prepare os dados com `--baixar-dados` e escolha o kernel de `.venv`.

**Atenção às saídas:** o lançador atualiza os resultados das etapas escolhidas e as saídas dos notebooks originais. Guarde as versões que deseja preservar antes de reexecutar. Cada notebook é executado em kernel novo com o Python do lançador. O limite padrão é de 1.800 segundos por célula; `--timeout 3600` permite aumentá-lo.

## 5. Organização do repositório

```text
exportacoes-brasileiras-2019-2026/
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── executar.py
├── exportacoes_colab_comentado.ipynb
├── scripts/
│   ├── baixar_dados.py
│   ├── 01_leitura_validacao_exportacoes.py
│   └── 04_diagnostico_exploratorio.py
├── notebooks/
│   ├── 02_investigacao_correspondencia_sh.ipynb
│   └── 03_analise_exportacoes_h1_h2.ipynb
├── dados/brutos/                 # CSVs obtidos pelo código; não versionados
├── documentacao/
│   └── projeto_perguntas_objetivos.md
└── resultados/                   # Quatro XLSX e sete PNGs do fluxo local
```

O notebook principal contém seu próprio código de análise e não chama scripts ou outros notebooks. O lançador local reutiliza os dois notebooks originais de `notebooks/`; os cálculos gráficos não são duplicados em `executar.py`.

## 6. Resultados e evidências

| Figura | Conteúdo |
|---|---|
| `exp_01_evolucao.png` | Série mensal e totais dos meses disponíveis, com 2026 parcial identificado. |
| `exp_02_comparacao_anos.png` | Acumulados de meses equivalentes e variações interanuais. |
| `exp_03_destinos.png` | Ranking final dos destinos e trajetórias dos líderes de 2019. |
| `exp_04_concentracao_destinos.png` | Evolução de CR5, CR10 e HHI dos destinos. |
| `exp_05_produtos.png` | Principais SH2/SH4 e trajetórias de participação. |
| `exp_06_composicao_produtos.png` | Participações de dez SH4 selecionados retrospectivamente. |
| `exp_07_contribuicoes_2020.png` | Contribuições SH4 para a diferença de FOB entre 2020 e 2019. |

**Fluxo local completo:** as planilhas `controle_leitura_exportacoes.xlsx`, `investigacao_correspondencia_sh.xlsx`, `analise_exportacoes_h1_h2.xlsx` e `diagnostico_exploratorio.xlsx` ficam em `resultados/`. O código dos PNGs está no notebook 03, a partir do BLOCO 6. O diagnóstico complementar verifica duplicidades inclusive entre blocos com SQLite temporário, sem excluir registros automaticamente.

**Notebook principal do Colab:** gera os sete PNGs, a planilha H1/H2 e `resumo_execucao.json`; compacta os nove arquivos e inicia seu download. Não grava resultados no Drive do autor.

**Fórmulas do Excel:** openpyxl grava fórmulas, mas não calcula seus valores armazenados. Após regenerar os XLSX, recalcule e salve no Excel/LibreOffice se precisar desse cache. As tabelas e os gráficos calculados em Python não dependem disso.

## 7. Verificações de execução

Em **10/12/2026**, o notebook de obtenção automática dos dados foi executado no Google Colab e as saídas foram conferidas. A cópia comentada preserva o código e os sete gráficos dessa execução.

O fluxo local atualizado também foi testado, em uma cópia do repositório inicialmente sem CSVs, com Python 3.14.4 e bibliotecas compatíveis já instaladas:

- Download público integral, sem credenciais do autor, com hashes conferidos.
- `--etapa todas` concluído com código de saída **0**.
- **12.153.471 registros reais** processados; sete gráficos e quatro planilhas gerados.
- Conservação do FOB nas agregações conferida; sete registros com pendência SH6 preservados.
- Diagnóstico original sem duplicatas integrais excedentes ou ausências segundo as regras implementadas.
- Cache válido reutilizado; CSV divergente recusado sem sobrescrita.

O teste local não foi uma instalação limpa de todas as dependências e não é uma garantia de disponibilidade futura do provedor ou de execução em qualquer ambiente. A reprodutibilidade técnica não substitui validação externa dos dados ou avaliação acadêmica.

## 8. Limites, autoria e licença

- **Valor, não volume:** FOB em US$ correntes; variações podem refletir preços, quantidades e composição.
- **Cobertura explícita:** concentração anual e subperíodos usam janeiro–novembro em todos os anos; a decomposição 2020–2019 usa janeiro–dezembro em ambos.
- **Fonte e completude:** data original de extração não informada; totais não conciliados externamente com publicação oficial.
- **Produtos:** SH2/SH4 por prefixo NCM, sem harmonização histórica certificada ou validação de todas as descrições datadas.
- **Preservação:** zeros e pendências SH6 permanecem na base; um valor extremo não é automaticamente um erro.
- **Interpretação:** CR5/CR10/HHI são descritivos, sem limiares concorrenciais arbitrários ou identificação causal de pandemia/governos.

Academia Co-scientist prestou assistência de IA à programação, organização, documentação e testes. O resumo calculado do notebook está identificado como automático; não substitui a análise crítica do autor, responsável pelo conteúdo e pela revisão da entrega.

O código de autoria do projeto está sob [licença MIT](LICENSE). Essa licença não se estende automaticamente aos dados ou a materiais de terceiros.

**Não versionar:** CSVs brutos, ZIP de dados, `.venv/` e `.cache_exportacoes/`. O `.gitignore` os exclui; não use `git add -f` para contornar essa proteção. Para a avaliação, registre o commit publicado dentro do prazo e confira se os links apontam para a versão escolhida.
