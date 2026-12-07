# Exportações brasileiras por período: evolução do valor FOB e concentração por destino e produto, 2019–2026

**Francisco Carlos Lourenço da S. Almeida**  
Curso de Pós-graduação em Ciência de Dados e IA  
Pontifícia Universidade Católica do Rio de Janeiro (PUC-Rio)

**Minuta inicial para revisão do autor — não submetida e não publicada.** Os resultados descrevem os arquivos recebidos. A conciliação externa com o MDIC e a harmonização histórica das classificações permanecem pendentes. As definições dos indicadores foram fundamentadas em referências metodológicas verificadas; o diálogo com estudos empíricos sobre a pauta brasileira ainda deverá ser ampliado antes de uma submissão. Revista ou evento: a definir. A afiliação informa o vínculo discente declarado pelo autor, sem atribuir endosso institucional ao estudo.

## Resumo

Este estudo descreve a evolução do valor FOB nominal das exportações brasileiras de mercadorias e sua concentração por destino e produto nos arquivos de 2019–2026 fornecidos pelo autor, com origem declarada no MDIC/Comex Stat. Foram processados 12.153.471 registros em blocos, preservando valores zero e ocorrências com pendência de classificação. As comparações anuais utilizaram janeiro–novembro em todos os anos; a comparação de 2020 com 2019 considerou os 12 meses. Foram calculados participações, CR5, CR10 e HHI por destino e por prefixos SH2/SH4 derivados do NCM. No acumulado de janeiro–novembro de 2026, o valor exportado foi de US$ 356,75 bilhões, 12,34% acima do mesmo intervalo de 2025. Entre 2019 e 2026, na janela comum, o CR5 dos destinos passou de 52,01% para 49,16%, enquanto o CR5 dos SH4 passou de 39,65% para 44,56%. A variação anual de 2020 contra 2019 foi de −US$ 11,95 bilhões. Os resultados indicam movimentos distintos de concentração entre destinos e produtos na codificação utilizada, sem identificar efeitos causais. Sua interpretação definitiva depende da conciliação dos totais com a fonte e da validação histórica da nomenclatura.

**Palavras-chave:** exportações brasileiras; valor FOB; concentração; comércio exterior; análise descritiva.

## 1. Introdução

A evolução do valor exportado e a distribuição desse valor entre destinos e produtos são dimensões distintas de uma análise do comércio exterior. Um aumento do total pode coexistir com mudanças nas participações dos principais destinos, assim como a distribuição por produto pode se alterar sem reproduzir o movimento observado por país. Reis e Farole incluem as participações dos produtos e destinos líderes e o HHI entre as medidas de concentração da pauta exportadora [4, pp. 15 e 41]. Neste trabalho, essas dimensões foram examinadas separadamente, com denominadores e janelas temporais explícitos.

O problema de pesquisa consiste em descrever como o valor FOB das exportações brasileiras de mercadorias se distribui e evolui entre países de destino e categorias de produtos, de 2019 ao último mês presente no arquivo de 2026. H1 orienta a investigação da concentração por destino; H2 orienta a análise da concentração e das mudanças de composição por produto. Essas formulações são expectativas exploratórias, não hipóteses confirmatórias cuja aceitação ou rejeição dependa de testes de significância.

Neste estudo, foram organizadas séries mensais, participações e indicadores de concentração, com comparação entre meses equivalentes e investigação da integridade das correspondências cadastrais. O ano de 2020 e os subperíodos 2019–2022 e 2023–2026 foram utilizados como recortes descritivos. O desenho não identifica efeitos da pandemia ou de administrações presidenciais. Esta minuta se concentra nos métodos e nos resultados já calculados. As referências metodológicas fundamentam as definições dos indicadores; não constituem evidência sobre os valores encontrados nos arquivos brasileiros nem uma revisão da literatura empírica nacional.

## 2. Dados e métodos

### 2.1 Fonte, cobertura e medida financeira

Foram utilizados oito arquivos anuais, de `EXP_2019.csv` a `EXP_2026.csv`, e sete cadastros auxiliares, fornecidos e declarados como provenientes da base bruta do MDIC/Comex Stat [1]. O conjunto principal contém 12.153.471 registros e 95 combinações observadas de ano e mês. Os arquivos de 2019–2025 apresentam os 12 meses; o de 2026 apresenta janeiro–novembro. A presença de um mês não demonstra sua completude. As datas originais de extração não foram informadas, e os totais não foram conciliados com publicação externa da fonte.

A página oficial de dados abertos apresenta o esquema dos arquivos detalhados por NCM e informa janeiro–novembro de 2026 como o último período disponível na consulta de 6 de dezembro de 2026 [1]. O endereço do sistema Comex Stat também foi identificado como referência institucional para consulta [2]. Os cálculos deste estudo utilizaram os CSVs fornecidos de downloads anteriores, baixados manualmente na fonte de dados e adicionados a pasta de dados, não uma nova extração realizada pela interface do Python. A data de consulta das páginas não substitui a data original de extração dos arquivos.

A variável principal foi `VL_FOB`, expressa em dólares dos Estados Unidos correntes. As somas e as variações descrevem valor financeiro nominal, não volume físico. O desenho não separa os componentes de preço, quantidade e composição. A contagem de registros também não foi interpretada como número de empresas ou operações comerciais.

### 2.2 Leitura, validação e correspondência cadastral

Os arquivos foram lidos em blocos, com códigos tratados como texto para preservar zeros à esquerda e medidas convertidas em inteiros. A etapa inicial verificou o esquema, o ano, os meses, os campos ausentes e o formato não negativo das medidas, além das correspondências diretas de NCM, país, UF e unidade aduaneira. Não houve deduplicação automática, imputação ou exclusão de registros com FOB zero. O manual metodológico consultado, versão 1.1 de 2020, descreve a natureza estatística dos dados e procedimentos de agregação e arredondamento (seção 3.2, pp. 8–9) [3]. A preservação dos zeros foi uma decisão deste processamento; essa documentação não permite atribuir uma causa específica a cada zero observado.

A investigação da cadeia NCM → SH6 identificou sete registros cujo NCM existe no cadastro, mas cujo SH6 não aparece na tabela local `NCM_SH.csv`. São dois registros em 2025 e cinco em 2026, somando US$ 12.396. Essas ocorrências foram preservadas e documentadas. A presença de um código no cadastro NCM não foi confundida com a presença de sua descrição na segunda tabela.

Para agregar produtos, foram derivados SH2 e SH4 dos dois e quatro primeiros dígitos do NCM. Trata-se de uma regra estrutural, não de harmonização histórica entre versões. As descrições disponíveis no cadastro local foram usadas com ressalva. O caso de resíduos de cádmio no NCM `81126100`, cujo nome não é refletido integralmente na descrição local do grupo SH4 `8112`, exemplifica a necessidade de revisão dos rótulos e de suas versões. A causa histórica dessa divergência não foi certificada.

Os totais mensais das agregações por destino, SH2 e SH4 foram comparados ao total mensal de origem. Os notebooks também verificaram as somas das participações e a conservação do FOB nas contribuições de 2020. Hashes SHA-256 identificam as entradas e permitem verificar alterações dos arquivos durante a execução.

### 2.3 Janelas temporais e seleção dos líderes

As comparações anuais de participação e concentração utilizaram janeiro–novembro em todos os anos. Os totais de todos os meses disponíveis foram apresentados separadamente, com identificação de 2026 como parcial. A comparação de 2020 com 2019 utilizou janeiro–dezembro de ambos os anos.

Os resumos de 2019–2022 e 2023–2026 usaram janeiro–novembro em cada ano, totalizando 44 meses por subperíodo. A participação agregada de uma categoria foi calculada pela razão entre seu FOB somado e o FOB total somado na mesma janela, não pela média simples das participações anuais. Para um subperíodo P e total anual comparável T(t), a regra foi `p(i,P) = Σ(t em P) FOB(i,t) / Σ(t em P) T(t)`. Essa razão equivale à média das participações anuais ponderada por `w(t) = T(t) / Σ(t em P) T(t)`. CR5, CR10 e HHI foram então calculados sobre as participações agregadas; não se calculou a média dos indicadores anuais. A janela de meses comuns e essa agregação foram escolhas do desenho deste estudo, explicitadas para reprodução, e não recomendações específicas atribuídas às referências bibliográficas.

Os rankings de 2026 mostram os líderes naquele ano. Nas trajetórias, foi acompanhado um grupo fixo de cinco líderes de 2019 em cada dimensão. O mapa de calor selecionou os dez SH4 com maior FOB somado na janela comum de todos os anos; essa escolha é retrospectiva e não deve ser interpretada como seleção preditiva.

### 2.4 Participações, concentração e contribuições

Para a categoria i no período t, a participação foi definida como `p(i,t) = FOB(i,t) / FOB(total,t)`. A razão de concentração dos k maiores componentes foi calculada como `CRk(t) = Σ(j=1 até k) p(j,t)`, após ordenar as participações de forma decrescente. Foram escolhidos k = 5 e k = 10. A definição geral de razão de concentração como soma das maiores participações está explicitada em Kvålseth [5, seção 1]; a aplicação a produtos e destinos exportadores foi apoiada em Reis e Farole [4, p. 41]. A escolha de apresentar CR10, além de CR5, pertence ao desenho deste estudo, sem pressupor um ponto de corte recomendado por essas fontes.

O HHI foi calculado como `HHI(t) = Σ(i=1 até N) p(i,t)²`, com as participações em frações, conforme a definição por soma dos quadrados [4, p. 41, equação 1.5; 5, seção 1]. Foi utilizada a versão bruta, sem raiz quadrada nem correção pelo número de categorias. Sua escala foi mantida em frações, e não multiplicada por 10.000. Para um universo de N categorias, o mínimo teórico é `1/N` quando todas têm o mesmo peso, e o máximo é 1 quando uma categoria responde por todo o valor. A indicação genérica de escala 0–1 nas figuras não significa que zero seja atingível para N finito. Os resultados não foram tratados como diretamente intercambiáveis com índices normalizados divulgados por outras fontes.

Os indicadores por destino mantiveram todos os códigos no denominador, inclusive categorias especiais. Os níveis SH2 e SH4 foram analisados separadamente, sem somá-los entre si. A unidade da análise foi o destino ou a categoria de produto, não a firma em um mercado concorrencial. Não foram aplicados limiares antitruste, inferências sobre poder de mercado ou uma classificação binária de concentração alta ou baixa.

A contribuição absoluta de cada SH4 para a variação de 2020 foi definida como `ΔFOB(i) = FOB(i,2020) − FOB(i,2019)`. A soma dessas diferenças reproduziu a variação do FOB total. A variação interanual dos acumulados comparáveis foi calculada como `100 × [FOB(t)/FOB(t−1) − 1]`, usando os mesmos meses nos dois anos. Não foram produzidos testes confirmatórios ou intervalos de confiança para os totais dos arquivos processados; as diferenças relatadas foram medidas descritivas do conjunto recebido.

### 2.5 Ambiente computacional e reprodução

A execução da análise foi realizada em Python 3.15.4. O pandas 3.1.1 foi utilizado para leitura, validação e agregação dos dados; o NumPy 2.5.5, para operações numéricas e verificações de consistência; o Matplotlib 3.1.2, para geração das figuras; e o openpyxl 3.1.5, para escrita e leitura das planilhas Excel. O processamento inicial de validação utilizou blocos de até 500.000 linhas, e os notebooks de investigação e análise utilizaram blocos de até 250.000 linhas. Esses parâmetros limitaram o tamanho de cada bloco, sem selecionar uma amostra dos registros.

As versões de Python e pandas informadas correspondem ao registro da execução salva no notebook de análise H1/H2 em 7 de dezembro de 2026.

O lançador do projeto utilizou nbformat 5.11.1 e nbclient 0.11.0 para executar os notebooks em kernels novos. As versões principais do processamento foram registradas nas abas `Ambiente` e nos notebooks. Os hashes das entradas foram conferidos antes e depois das etapas que os registraram. As versões exatas desta execução foram distinguidas das faixas de instalação permitidas no `requirements.txt`; uma instalação futura dentro dessas faixas não implica um ambiente idêntico.

As somas e os indicadores foram calculados em Python. As planilhas também receberam fórmulas de participações, concentração e diferenças, recalculadas no LibreOffice para as cópias distribuídas no pacote. Não foi pressuposto que openpyxl avaliasse fórmulas. Nenhum resultado estatístico dependeu de ler uma fórmula ainda não recalculada no Excel. O código dos gráficos permaneceu no notebook, junto às explicações e aos resultados da execução.

## 3. Resultados

### 3.1 Evolução do valor exportado

Nos arquivos com janeiro–dezembro presentes, o FOB disponível passou de US$ 221,13 bilhões em 2019 para US$ 209,18 bilhões em 2020, US$ 334,14 bilhões em 2022 e US$ 348,28 bilhões em 2025. Esses valores são somas dos registros recebidos, não totais certificados por conciliação externa. A série mensal e as barras anuais disponíveis são apresentadas na Figura 1.

Na janela comparável de janeiro–novembro, o FOB foi de US$ 202,66 bilhões em 2019, US$ 190,73 bilhões em 2020 e US$ 356,75 bilhões em 2026. Frente ao mesmo intervalo de 2025, o acumulado de 2026 cresceu 12,34% em termos nominais (Figura 2). O uso de meses equivalentes evita a comparação direta entre 11 e 12 meses, mas não constitui ajuste de preços ou dessazonalização.

### 3.2 Destinos e concentração — H1

A China foi o principal destino em janeiro–novembro de 2026, com 28,55% do FOB da janela, seguida pelos Estados Unidos, com 9,98%, e pela Argentina, com 4,02%. A Figura 3 distingue esse ranking do acompanhamento do grupo fixo dos cinco líderes de 2019.

O CR5 dos destinos passou de 52,01% em 2019 para 49,16% em 2026, diferença de −2,85 pontos percentuais. O HHI passou de 0,1081 para 0,1013 (Tabela 1). A trajetória não foi monotônica: o HHI de 2020 foi de 0,1278 e o de 2022, de 0,0957. Assim, a comparação entre os extremos não resume toda a oscilação anual mostrada na Figura 4.

### 3.3 Produtos e composição — H2

Em janeiro–novembro de 2026, o SH4 `2709`, descrito no cadastro local como óleos brutos de petróleo ou de minerais betuminosos, respondeu por 16,70% do FOB. O SH4 `1201`, soja, respondeu por 13,44%, e o SH4 `2601`, minérios de ferro e seus concentrados, por 6,70%. Os rankings SH2/SH4 e as trajetórias dos líderes de 2019 são apresentados na Figura 5. A Figura 6 mostra a variação das participações do grupo retrospectivamente selecionado de dez SH4.

Na codificação estrutural utilizada, o CR5 dos SH4 passou de 39,65% para 44,56% entre 2019 e 2026, enquanto o HHI passou de 0,0453 para 0,0602. Os SH2 também apresentaram aumento desses indicadores entre os extremos (Tabela 1). Esses resultados descrevem maior concentração do valor nas categorias agregadas utilizadas, mas sua comparabilidade econômica permanece condicionada à revisão histórica dos códigos.

**Tabela 1. Concentração em janeiro–novembro, nos extremos do período.**

| Dimensão | Ano | CR5 (%) | CR10 (%) | HHI (0–1) |
|---|---:|---:|---:|---:|
| Destinos | 2019 | 52,01 | 62,15 | 0,1081 |
| Destinos | 2026 | 49,16 | 60,02 | 0,1013 |
| SH2 | 2019 | 49,83 | 68,78 | 0,0657 |
| SH2 | 2026 | 55,71 | 72,02 | 0,0881 |
| SH4 | 2019 | 39,65 | 52,67 | 0,0453 |
| SH4 | 2026 | 44,56 | 58,47 | 0,0602 |

*Fonte: cálculos reproduzidos na aba `Concentracao` da planilha de análise. SH2/SH4 derivados por prefixo, sem harmonização histórica certificada. Percentuais e índices arredondados apenas na apresentação.*

### 3.4 Comparação entre subperíodos

A concentração dos destinos foi menor no agregado de 2023–2026 que no de 2019–2022 pelos três indicadores. Nos níveis SH2 e SH4, os indicadores foram maiores no segundo subperíodo (Tabela 2). A direção desses contrastes coincide com a observada entre os extremos anuais, mas suas magnitudes não são equivalentes: as participações por subperíodo ponderam os componentes pelo FOB somado nos respectivos 44 meses.

**Tabela 2. Concentração agregada por subperíodo, com janeiro–novembro de cada ano.**

| Dimensão | Subperíodo | Meses | CR5 (%) | CR10 (%) | HHI (0–1) |
|---|---|---:|---:|---:|---:|
| Destinos | 2019–2022 | 44 | 51,30 | 61,55 | 0,1113 |
| Destinos | 2023–2026 | 44 | 50,85 | 61,23 | 0,1068 |
| SH2 | 2019–2022 | 44 | 53,42 | 70,44 | 0,0744 |
| SH2 | 2023–2026 | 44 | 53,79 | 71,68 | 0,0794 |
| SH4 | 2019–2022 | 44 | 43,18 | 56,84 | 0,0544 |
| SH4 | 2023–2026 | 44 | 43,80 | 58,47 | 0,0561 |

*Fonte: aba `Periodos` da planilha de análise. Participações calculadas por razões de somas, não por médias anuais. Os recortes não identificam efeitos de governos.*

### 3.5 Contribuições para a variação de 2020 contra 2019

A diferença entre os totais de janeiro–dezembro de 2020 e 2019 foi de −US$ 11.946.565.992. A maior contribuição negativa entre os SH4 foi a de `2709`, com −US$ 4.585.681.373. A maior contribuição positiva foi a de `1701`, açúcares de cana ou de beterraba e sacarose quimicamente pura no estado sólido, com US$ 3.565.048.295.

A Figura 7 apresenta as dez maiores contribuições em valor absoluto, o saldo das demais categorias e a variação total. A decomposição mostra como as diferenças contábeis das categorias compõem o saldo agregado; não estima quanto da mudança foi causado pela pandemia. Tampouco uma contribuição positiva significa, isoladamente, ganho de participação ou crescimento de volume físico.

## 4. Discussão e limitações

Os resultados mostram que a concentração por destino e a concentração por produto não tiveram o mesmo movimento entre os extremos examinados. Na janela comum, os indicadores de destinos foram menores em 2026 que em 2019, enquanto os indicadores de produtos foram maiores na classificação por prefixos utilizada. Por isso, a descrição da pauta não pode ser reduzida a um único diagnóstico de concentração das exportações.

A apresentação conjunta de CR5, CR10 e HHI também exige distinguir o que cada medida resume. Os CR consideram apenas os maiores componentes, enquanto o HHI incorpora toda a distribuição por meio dos quadrados das participações. Kvålseth discute diferenças de sensibilidade entre medidas e limitações da interpretação de seus valores [5]. Neste estudo, as variações foram interpretadas na escala de cada indicador; não se afirmou que uma redução percentual do HHI equivalesse à mesma redução percentual de uma propriedade econômica subjacente. As definições de [4–5] foram utilizadas sem adotar novos índices propostos na literatura ou transportar limiares de concentração de firmas para as exportações.

O aumento nominal do FOB também exige interpretação separada da composição. Os dados utilizados não permitem atribuir a evolução observada a preços, quantidades ou demanda final sem informações e análises adicionais. A mesma cautela vale para os recortes temporais: igualar o número de meses melhora a comparabilidade da cobertura, mas não torna os subperíodos equivalentes em suas condições econômicas.

A limitação mais imediata é a ausência de conciliação externa dos totais e da completude mensal. Os hashes e os testes internos demonstram quais arquivos foram usados e que as agregações preservaram seus valores; não demonstram que o conjunto recebido coincide integralmente com um recorte oficial específico. A segunda limitação é a classificação histórica. Prefixos permitem construir agregações sem perder os sete registros com falha SH6, mas não garantem que todas as categorias tenham o mesmo conteúdo econômico em todos os anos.

As figuras de líderes mostram subconjuntos, não toda a pauta. A seleção retrospectiva do mapa de calor descreve os produtos que tiveram maior valor somado no próprio período analisado. Não houve ajuste sazonal, análise causal ou aprofundamento dos cruzamentos país–produto. A discussão com estudos anteriores permanece pendente nesta minuta, e nenhuma prioridade ou novidade científica em relação à literatura é reivindicada.

## 5. Conclusão

No estudo, a análise de janeiro–novembro identificou aumento nominal do FOB de 2026 frente a 2025, redução da concentração por destino entre 2019 e 2026 e aumento da concentração por produto na classificação estrutural utilizada. A decomposição de 2020 contra 2019 identificou contribuições de sinais opostos entre os SH4, cuja soma reproduziu a queda do total anual.

Esses resultados constituem uma descrição reproduzível do conjunto processado. Não confirmam efeitos de governo ou da pandemia e não dispensam a conciliação com a fonte. A conclusão sobre mudanças econômicas da pauta deverá ser reavaliada após a validação das versões da nomenclatura e a investigação das pendências de cobertura.

## Disponibilidade de dados e código

O pacote `exportacoes-brasileiras-2019-2026.zip` reúne os CSVs fornecidos, o script de validação e os notebooks comentados. As entradas ficam em `dados/brutos/`, os notebooks em `notebooks/` e os resultados em `resultados/`. O código que gera as sete figuras está no notebook `03_analise_exportacoes_h1_h2.ipynb`, a partir do BLOCO 6. As planilhas registram os hashes e as versões do ambiente. O `.gitignore` mantém os dados brutos fora do versionamento por padrão.

O código, os notebooks, a documentação e os resultados do projeto estão disponíveis em https://github.com/ChicoCarlos/exportacoes-brasileiras-2019-2026. O código de autoria do projeto está sob licença MIT, conforme o arquivo LICENSE; essa licença não se estende automaticamente aos dados ou a materiais de terceiros. Os CSVs brutos não estão incluídos no repositório e devem ser disponibilizados separadamente em dados/brutos/, conforme as orientações do README. O artigo permanece como minuta em revisão, não submetida e não publicada academicamente. A disponibilização do projeto no GitHub não equivale à publicação científica do artigo. As datas originais de extração dos dados permanecem não informadas.

## Figuras associadas

As sete figuras já produzidas acompanham o pacote na pasta `resultados/`: Figura 1, `exp_01_evolucao.png`; Figura 2, `exp_02_comparacao_anos.png`; Figura 3, `exp_03_destinos.png`; Figura 4, `exp_04_concentracao_destinos.png`; Figura 5, `exp_05_produtos.png`; Figura 6, `exp_06_composicao_produtos.png`; Figura 7, `exp_07_contribuicoes_2020.png`. Seus rodapés explicitam as janelas e as ressalvas de fonte e classificação. As imagens não foram duplicadas nesta minuta.

## Autoria, assistência de IA e declarações

Francisco Carlos Lourenço da S. Almeida é o único autor humano confirmado. Uma IA Co-scientist foi utilizado como ferramenta de inteligência artificial no apoio à programação, à análise descritiva dos dados, à organização do projeto e à preparação desta minuta. A ferramenta não é apresentada como autora acadêmica. A revisão final, a aprovação do conteúdo e a responsabilidade pelo trabalho coube ao humano.


## Referências

### Fontes de dados e documentação institucional

[1] BRASIL. Ministério do Desenvolvimento, Indústria, Comércio e Serviços. **Estatísticas de Comércio Exterior em Dados Abertos**. Publicado em: 20 ago. 2020. Atualizado em: 4 dez. 2026. Disponível em: https://www.gov.br/mdic/pt-br/assuntos/comercio-exterior/estatisticas/base-de-dados-bruta. Acesso em: 4 dez. 2026. Página que disponibiliza as bases brutas e as tabelas de correlações de códigos e classificações. A consulta à página não certifica que uma extração atual reproduza os arquivos fornecidos; data original de extração: não informada.

[2] BRASIL. Ministério do Desenvolvimento, Indústria, Comércio e Serviços. **Comex Stat**. [s.d.]. Disponível em: https://comexstat.mdic.gov.br/pt/home. Acesso em: 4 dez. 2026. Endereço do sistema institucional de consulta. A página utiliza conteúdo dinâmico e não retornou texto extraível nesta consulta; não foi realizada nova extração de dados pela interface para este estudo.

[3] BRASIL. Ministério da Economia. Secretaria de Comércio Exterior. **Manual de utilização dos dados estatísticos do comércio exterior brasileiro**. Versão 1.1. Brasília, DF: Ministério da Economia, 2 abr. 2020. Disponível em: https://balanca.mdic.gov.br/balanca/manual/Manual.pdf. Referência conferida na cópia do PDF já consultada neste projeto, especialmente seção 3.2, pp. 8–9. A autoria institucional corresponde à edição de 2020; não se afirma que seja a edição mais recente nem que certifique a vigência das classificações dos arquivos de 2026.

### Referências metodológicas

[4] REIS, José Guilherme; FAROLE, Thomas. **Trade Competitiveness Diagnostic Toolkit**. Washington, DC: World Bank, 2012. Especialmente p. 15 e p. 41, equação 1.5. DOI: https://doi.org/10.1596/978-0-8213-8937-9. Texto completo: https://documents1.worldbank.org/curated/en/519491468152381674/pdf/673620PUB0EPI007869B009780821389379.pdf. Acesso em: 6 dez. 2026. A obra foi utilizada para fundamentar as medidas de concentração por produto/destino e a fórmula do HHI, não para validar os resultados brasileiros ou justificar causalidade.

[5] KVÅLSETH, Tarald O. **Measurement of market (industry) concentration based on value validity**. PLOS ONE, v. 17, n. 7, e0264613, 2022. DOI: https://doi.org/10.1371/journal.pone.0264613. Texto completo: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0264613. Acesso em: 6 dez. 2026. Foram utilizadas as definições de CR e HHI da seção 1 e a discussão de interpretação e sensibilidade. O índice alternativo proposto pelo autor não foi implementado neste estudo.

### Materiais internos e rastreabilidade

**Materiais do projeto de Francisco Carlos Lourenço da S. Almeida:** plano de pesquisa; script de leitura e validação; notebooks de investigação de correspondência SH e análise H1/H2; planilhas `investigacao_correspondencia_sh.xlsx` e `analise_exportacoes_h1_h2.xlsx`. Documentos de trabalho, sem DOI ou publicação atribuídos. As Tabelas 1 e 2 e os valores do texto foram conferidos nas planilhas existentes. Os hashes identificam os arquivos analisados; não substituem a conciliação externa.

As referências [1–3] documentam as fontes institucionais e as orientações da SECEX; as referências [4–5] fundamentam as definições e os limites de interpretação das medidas de concentração. As escolhas específicas de janela temporal, ponderação por valor e seleção dos líderes foram explicitadas como parte do desenho deste estudo. Essa fundamentação metodológica não substitui uma revisão de estudos empíricos sobre a composição das exportações brasileiras.

**Pendências antes da submissão:** concluir a conciliação dos dados com a fonte e a verificação histórica dos produtos; ampliar o diálogo com a literatura empírica brasileira; ajustar o texto às normas do destino escolhido; confirmar as declarações do autor e obter sua revisão científica final. A inclusão das referências e do ambiente computacional conclui esta revisão metodológica, não essas validações externas.
