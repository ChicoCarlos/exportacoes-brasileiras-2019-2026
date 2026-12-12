# Exportações brasileiras por período: avaliação por volume financeiro, por país de destino e categoria de produtos

## SPRINT MVP — EXPORTAÇÃO BRASILEIRA (MDIC, 2019–2026)

# Francisco Carlos Lourenço da Silva Almeida 
**Google Colab:** https://colab.research.google.com/drive/1An_6jb56Psbfb0zoovOJiiv324z6I42J
**Repositório GitHub:** https://github.com/ChicoCarlos/exportacoes-brasileiras-2019-2026

- Matrícula: 4052026001324
- Curso: Pós-graduação em Ciência de Dados 
- Instituição: PUC-Rio

**Documento de escopo, perguntas, objetivos e procedimentos analíticos.** A seção 1 apresenta o plano de pesquisa; as seções 2 a 5 documentam as variáveis, o ambiente, os diagnósticos executados e as decisões de preparação. Verificações internas não certificam a completude econômica dos arquivos nem substituem a conciliação externa. Utiliza-se **valor financeiro exportado**, e não volume físico, para designar `VL_FOB`.

## 1. Problema de pesquisa

Como se distribui e evolui o valor FOB das exportações brasileiras de mercadorias entre países de destino e categorias de produtos, de 2019 até o último mês disponível de 2026? Quais mudanças são observadas na concentração dos destinos, na composição da pauta e na participação dos principais produtos?

## 1.1 Contexto, delimitação e ajustes na definição do problema

O estudo utiliza os arquivos brutos de exportação do MDIC/Comex Stat e as tabelas auxiliares necessárias à identificação dos países e à classificação dos produtos. O período abrange a pandemia de COVID-19 e os subperíodos de administração presidencial de 2019–2022 e 2023–2026. Esses marcos organizam a descrição, mas **não permitem atribuir as diferenças observadas a governos ou identificar efeitos causais da pandemia**.

A medida principal será o `VL_FOB`, expresso em **dólares dos Estados Unidos correntes, sem ajuste de inflação**. Variações dessa medida podem refletir preços, quantidades e composição dos produtos e destinos. Assim, picos de valor exportado não serão interpretados automaticamente como aumento de demanda ou de volume físico.

O recorte cobre exportações de **mercadorias**, não uma base geral de exportações de serviços. Na valoração estatística FOB, considera-se o valor das mercadorias na fronteira aduaneira do país exportador, excluindo, em termos gerais, frete e seguro internacionais após essa fronteira. A cláusula contratual FOB dos Incoterms é específica do transporte aquaviário e não deve ser usada como definição literal de todos os registros da base, que pode incluir outros meios de transporte.

As dimensões iniciais serão **mês, país de destino e categoria de produto**. País de destino é a dimensão registrada na base; não identifica necessariamente o comprador individual nem o consumidor final da mercadoria.

As categorias serão organizadas hierarquicamente: **SH2** para o panorama, **SH4** para o detalhamento principal e **NCM de oito dígitos (`CO_NCM`)** para consultas específicas. SH4 e NCM não são classificações equivalentes. As correspondências e mudanças de nomenclatura entre anos precisarão ser verificadas antes de construir séries comparáveis.

Os dados de 2026 serão tratados como parciais. O último mês disponível e sua completude serão verificados e registrados. A análise distinguirá:

- **Totais anuais completos:** anos cuja cobertura de janeiro a dezembro tenha sido confirmada.
- **Acumulados comparáveis:** janeiro até o mesmo mês de corte em todos os anos comparados, sem comparar diretamente o parcial de 2026 com anos completos.
- **Subperíodos:** evolução anual e mensal apresentada antes de qualquer resumo de 2019–2022 e 2023–2026. Os resumos serão normalizados por participação e terão duração e cobertura explicitadas; não serão comparados apenas por somas brutas.

O processamento em blocos (*chunks*), informado, será documentado e verificado. Reprodutibilidade exigirá também registro das fontes, datas de extração, versões das tabelas auxiliares, filtros, regras de agregação e verificações de conservação do `VL_FOB`.

**Nota metodológica — registros com FOB zero.** Os registros com `VL_FOB = 0` serão preservados, pois valor zero publicado não equivale necessariamente à ausência de operação. A base utilizada não identifica municípios, não permitindo atribuir esses registros a municípios sem exportação. A documentação da SECEX descreve procedimentos de agregação e arredondamento, mas não estabelece a causa de cada zero observado. Esses registros não alteram as somas de FOB nem os indicadores de concentração calculados exclusivamente a partir das participações no valor total positivo, mas podem afetar contagens de registros e de códigos distintos. Sua interpretação considerará as demais medidas e a metodologia da fonte, sem exclusão automática. **Fonte:** [Manual de utilização dos dados estatísticos do comércio exterior brasileiro, versão 1.1, seção 3.2, pp. 8–9](https://balanca.mdic.gov.br/balanca/manual/Manual.pdf).

## 1.2 Perguntas e hipóteses de trabalho

As hipóteses abaixo são **expectativas exploratórias**, não hipóteses confirmatórias previamente calibradas por testes. Expressões como “fortemente concentrado” e “diferença visível” serão substituídas por indicadores e magnitudes. Sem um critério previamente justificado, não haverá classificação binária de alta/baixa concentração ou confirmação/rejeição das expectativas.

### H1 — Concentração por país de destino e mudanças entre períodos

**Pergunta:** qual parcela do valor exportado se concentra nos principais destinos e como essa concentração e suas participações evoluem entre 2019 e 2026, inclusive nos dois subperíodos de administração presidencial?

**Expectativa exploratória:** uma parcela relevante das exportações se concentra em um conjunto reduzido de destinos, e a composição desse grupo e suas participações podem variar ao longo do período.

**Como verificar:**

- Calcular a participação de cada país no total de `VL_FOB` do período correspondente.
- Calcular a participação conjunta dos cinco e dos dez maiores destinos — **CR5 e CR10** — e o **índice Herfindahl–Hirschman (HHI)**, definido como a soma dos quadrados das participações. Serão usadas participações entre 0 e 1, mantendo o HHI nessa escala.
- Distinguir o ranking dos maiores destinos de cada período do acompanhamento de um conjunto fixo, por exemplo os líderes de 2019. O primeiro mede concentração atual; o segundo acompanha a trajetória dos mesmos destinos.
- Comparar anos completos e acumulados em meses equivalentes. Nas participações agregadas por subperíodo, usar a razão entre a soma do valor do destino e a soma do total no mesmo intervalo; essa medida é ponderada pelo valor exportado e difere da média simples das participações anuais.
- Relatar separadamente valores associados a códigos especiais ou sem correspondência de país, explicitando seu tratamento nos indicadores e denominadores.

**Limite interpretativo:** diferenças entre subperíodos não identificam efeito de administração presidencial.

### H2 — Concentração por produto e mudanças na composição da pauta

**Pergunta:** quais categorias concentram o valor exportado, como suas participações mudaram em 2020 frente a 2019 e como evoluíram nos anos seguintes até o corte disponível de 2026?

**Expectativa exploratória:** um conjunto reduzido de categorias responde por parcela relevante do total, com mudanças de participação e de posição no ranking ao longo do período.

**Como verificar:**

- Construir rankings e participações por SH2 e SH4; usar NCM para detalhamentos selecionados, sem misturar níveis no mesmo indicador.
- Calcular CR5, CR10 e HHI por produto, mantendo a mesma classificação e o mesmo universo comparável ao longo dos anos.
- Comparar 2020 com 2019 em valor, variação percentual e mudança de participação em **pontos percentuais**. Quando a base de comparação for zero, sinalizar que a variação percentual não é definida.
- Decompor a mudança do total pela contribuição absoluta das categorias, distinguindo crescimento de valor de ganho de participação.
- Acompanhar a persistência das mudanças nos anos seguintes e investigar os principais cruzamentos país–produto.

**Limite interpretativo:** a referência a 2020 contextualiza o período da pandemia, mas não isola seu efeito. Mudança de composição não será chamada automaticamente de mudança estrutural ou aumento de demanda. Alterações de códigos não poderão ser confundidas com aparecimento ou desaparecimento de produtos.

**Escopo do MVP:** a análise se restringe a H1 e H2, com foco na evolução do `VL_FOB`, na concentração por destino e produto e nas mudanças de composição. Não serão necessárias séries externas de câmbio ou Ibovespa.

## 1.3 Objetivo analítico

### Objetivo geral

Descrever e comparar a distribuição e a evolução do valor FOB nominal das exportações brasileiras de mercadorias entre países de destino e categorias de produtos, de 2019 até o último mês disponível de 2026, identificando padrões de concentração e mudanças de composição, respeitando a comparabilidade temporal e a integridade dos dados.

### Objetivos específicos

1. Verificar cobertura, granularidade, tipos de dados, códigos, registros ausentes e consistência das agregações e cruzamentos com as tabelas auxiliares.
2. Descrever a evolução mensal e anual do valor exportado, sua sazonalidade e suas variações interanuais.
3. Mensurar a concentração por destino e produto, acompanhando rankings, participações, CR5, CR10 e HHI.
4. Comparar 2020 com 2019 e os anos subsequentes, sem atribuição causal automática à pandemia.
5. Contrastar os subperíodos de administração presidencial como recortes descritivos, sem atribuir causalidade a governos e sem confundir durações ou coberturas diferentes.
6. Produzir tabelas, gráficos, código e interpretação reproduzíveis, com identificação do corte de 2026 e das revisões da fonte.

O estudo tem caráter **descritivo, exploratório e comparativo**. Não requer treinamento de modelos supervisionados nem precisa ser classificado como aprendizado não supervisionado. Também não pressupõe o uso de cadeias de Markov. Eventuais modelos ou testes constituirão extensões com pressupostos próprios, não condições para a realização do MVP.

**Situação da implementação.** A leitura e a validação integral, a investigação das sete pendências SH6 e a análise gráfica H1/H2 foram executadas. As seções seguintes registram também o diagnóstico descritivo complementar. Cruzamentos aprofundados país–produto, conciliação externa, datas de extração e harmonização histórica certificada permanecem pendentes. O uso de verbos no futuro na seção 1 descreve os objetivos do plano, não uma garantia de que todos os aprofundamentos estejam concluídos.

## 2. Dicionário de variáveis

### 2.1 Campos originais

Cada linha representa um registro estatístico com as dimensões publicadas na base. Não corresponde necessariamente a uma empresa ou a uma transação individual. Os tipos abaixo distinguem a natureza da variável de sua representação no código.

| Campo | Significado | Natureza e unidade | Representação e uso |
|---|---|---|---|
| `CO_ANO` | Ano de referência | Temporal discreta | `string` na validação; delimita os arquivos anuais. |
| `CO_MES` | Mês de referência | Temporal discreta, 01–12 | `string`; convertido em inteiro em colunas derivadas para ordenar e filtrar meses. |
| `CO_NCM` | Código da mercadoria na NCM | Categórica nominal | Texto de oito dígitos; preservar zeros à esquerda. |
| `CO_UNID` | Código da unidade estatística | Categórica nominal | Texto de dois dígitos; identifica a unidade de `QT_ESTAT`, não uma quantidade. |
| `CO_PAIS` | Código do destino, incluindo categorias especiais | Categórica nominal | Texto de três dígitos; agrupamento principal de H1. |
| `SG_UF_NCM` | UF do produto registrada na base | Categórica nominal | Texto de duas letras; não interpretar automaticamente como UF do porto de saída. |
| `CO_VIA` | Código da via de transporte | Categórica nominal | Texto de dois dígitos; dimensão logística, fora do foco central H1/H2. |
| `CO_URF` | Código da unidade da Receita Federal de despacho | Categórica nominal | Texto de sete dígitos; não equivale automaticamente a um porto físico. |
| `QT_ESTAT` | Quantidade na unidade estatística informada | Quantitativa, registrada como inteiro | `int64` após validação; descrever por `CO_UNID`, sem misturar unidades em uma média global. |
| `KG_LIQUIDO` | Peso líquido | Quantitativa de massa, em kg | `int64` após validação; grandeza física, não financeira. |
| `VL_FOB` | Valor exportado na valoração FOB | Quantitativa monetária, US$ nominais | `int64` após validação; medida central do projeto, sem deflacionamento. |

Os três campos de medidas são lidos inicialmente como texto para verificar formato e ausência antes da conversão. Massa e valor monetário são grandezas conceitualmente contínuas, embora os arquivos recebidos os registrem em inteiros.

### 2.2 Variáveis e indicadores derivados

| Variável/indicador | Definição operacional | Unidade e finalidade |
|---|---|---|
| SH2 | Dois primeiros dígitos de `CO_NCM` | Categoria nominal; panorama por capítulo. |
| SH4 | Quatro primeiros dígitos de `CO_NCM` | Categoria nominal; detalhamento por posição. |
| Total FOB | Soma de `VL_FOB` no agrupamento e janela definidos | US$ nominais; evolução e denominador das participações. |
| Participação `p(i,t)` | `FOB(i,t) / FOB(total,t)` | Fração ou percentual; composição por destino ou produto. |
| CR5 / CR10 | Soma das cinco/dez maiores participações, ordenadas em cada janela | Fração ou percentual; concentração nos líderes. |
| HHI | Soma dos quadrados de todas as participações em frações | Adimensional, bruto, sem raiz ou normalização; para N categorias, entre `1/N` e 1. |
| Variação interanual | `100 × [FOB(t)/FOB(t−1) − 1]` | Percentual; mesmos meses nos anos comparados. Base zero implica taxa indefinida. |
| Mudança de participação | `100 × [p(i,t) − p(i,t−1)]` | Pontos percentuais, não variação percentual. |
| Contribuição absoluta por SH4 | `FOB(i,2020) − FOB(i,2019)` | US$ nominais; janeiro–dezembro dos dois anos. |

SH2 e SH4 derivam de prefixos; isso não certifica equivalência econômica entre versões históricas. Os códigos especiais de destino integram o denominador. Não foram adotados limiares antitruste ou uma interpretação causal dos indicadores. O estudo não estabelece uma estrutura de variáveis dependentes e independentes para modelagem preditiva.

## 3. Ambiente e carregamento

### 3.1 Dependências

Foram usadas as seguintes dependências no processo de análise dos dados. As versões principais foram registradas nas abas `Ambiente`; as versões são um retrato da execução, distinto das faixas de instalação do `requirements.txt`.

| Dependência | Versão registrada | Utilização |
|---|---|---|
| Python | 3.15.4 | Scripts e notebooks. |
| pandas | 3.1.2 | Leitura, validação, cruzamentos e agregação. |
| NumPy | 2.5.5 | Operações numéricas, quantis e verificações. |
| Matplotlib | 3.11.2 | Sete conjuntos de figuras H1/H2. |
| openpyxl | 3.1.5 | Escrita e leitura das planilhas. |
| nbformat | 5.11.1 | Leitura e organização dos notebooks pelo lançador. |
| nbclient | 0.11.0 | Execução automatizada dos notebooks em sessões novas. |

O diagnóstico complementar utiliza também `sqlite3`, da biblioteca padrão do Python, para comparar registros completos entre blocos. Não requer instalar um servidor de banco de dados. A versão SQLite efetivamente usada fica na aba `Ambiente` de `diagnostico_exploratorio.xlsx`. Bibliotecas padrão como `pathlib`, `hashlib` e `tempfile` apoiam caminhos, hashes e arquivos temporários.

### 3.2 Entrada, leitura e execução

Os dados de entrada somam oito CSVs anuais (`EXP_2019.csv` a `EXP_2026.csv`) e sete auxiliares (`NCM`, `NCM_SH`, `PAIS`, `PAIS_BLOCO`, `UF`, `UF_MUN` e `URF`). O delimitador é `;`; as exportações são lidas com `utf-8-sig`, e os cadastros, com `cp1252`. Não há código municipal nos arquivos anuais; `UF_MUN` não permite distribuir as exportações estaduais entre municípios. `PAIS_BLOCO` possui relação potencialmente um-para-muitos e não deve ser anexada sem controlar a multiplicação dos registros e valores.

A validação inicial utiliza blocos de até 500.000 linhas; os notebooks e o diagnóstico complementar, até 250.000. Isso limita memória, mas não seleciona uma amostra. Linhas malformadas interrompem a leitura; não são descartadas silenciosamente. Os CSVs originais não são regravados.

| Código | Etapa e evidência |
|---|---|
| `01_leitura_validacao_exportacoes.py` | Esquema, ausências, formatos, meses, medidas, cadastros, zeros e conservação mensal/anual. |
| `02_investigacao_correspondencia_sh.ipynb` | Identificação e quantificação dos sete registros com pendência SH6. |
| `03_analise_exportacoes_h1_h2.ipynb` | Janelas temporais, participações, CR5/CR10/HHI, contribuições e gráficos. |
| `04_diagnostico_exploratorio.py` | Primeiras linhas, tipos, ausências, duplicidades entre blocos, quartis, dispersão e extremos. |

Na raiz do pacote extraído, `python executar.py --etapa exploracao` reproduz o diagnóstico complementar; `python executar.py --etapa todas` executa as quatro etapas. O script 04 depende do script 01 na mesma pasta.

As planilhas H1/H2 e de investigação contêm fórmulas recalculadas no LibreOffice para distribuição. O diagnóstico complementar importa estatísticas calculadas sobre os CSVs e usa fórmulas para média, IQR e limites. openpyxl não avalia fórmulas. Após regenerar planilhas, abri-las e salvá-las no Excel/LibreOffice atualiza seus valores armazenados; os resultados calculados em Python não dependem desse recálculo.

## 4. Análise exploratória dos dados

### 4.1 Dimensões, tipos e qualidade

O conjunto principal possui **12.153.471 registros e 11 campos**, com **95 combinações ano–mês**. A granularidade corresponde às oito dimensões de código da tabela original, com três medidas. Janeiro–dezembro está presente em 2019–2025; janeiro–novembro, em 2026. Presença de meses não certifica completude.

| Ano | Registros | Meses presentes | Registros com FOB zero |
|---|---:|---|---:|
| 2019 | 1.393.174 | jan–dez | 3.746 |
| 2020 | 1.344.556 | jan–dez | 3.715 |
| 2021 | 1.480.295 | jan–dez | 3.923 |
| 2022 | 1.495.868 | jan–dez | 4.036 |
| 2023 | 1.563.659 | jan–dez | 3.608 |
| 2024 | 1.603.796 | jan–dez | 3.811 |
| 2025 | 1.709.746 | jan–dez | 4.113 |
| 2026 | 1.562.377 | jan–nov | 3.530 |

**Primeiras linhas.** Abaixo, três registros iniciais de 2019, com seleção de campos apenas para legibilidade. A aba `Primeiras_linhas` contém os 11 campos e a identificação de origem dos cinco primeiros registros de cada arquivo.

| Registro | Ano/mês | NCM | Destino | Quantidade estatística | kg líquidos | FOB (US$) |
|---|---|---|---|---:|---:|---:|
| 1 | 2019/12 | `70193900` | `097` | 0 | 0 | 24 |
| 2 | 2019/12 | `85444200` | `063` | 99 | 96 | 9.299 |
| 3 | 2019/12 | `84099111` | `493` | 2 | 2 | 63 |

O início em dezembro mostra que a posição no arquivo não define uma sequência cronológica. O primeiro registro tem massa e quantidade zero, mas FOB positivo: zero não deve ser tratado automaticamente como ausência ou erro. As quantidades da amostra não devem ser somadas sem consultar `CO_UNID`.

**Tipos e ausências.** A leitura inicial é textual; após validação, as oito dimensões permanecem textuais e as três medidas passam a `int64`. Não foram encontrados campos ausentes segundo a leitura e as regras implementadas, nem medidas fora do formato de inteiro não negativo, meses inválidos ou anos divergentes do arquivo. Esse diagnóstico não detecta toda forma possível de informação economicamente incorreta. O detalhe por variável e ano está em `Tipos_ausencias`.

**Duplicidades.** O script 04 compara todos os valores das oito dimensões e das três medidas validadas, inclusive entre blocos, usando SQLite temporário e sem depender de hashes de linhas. Conta separadamente as repetições integrais excedentes e os grupos com as mesmas oito dimensões, ainda que as medidas difiram. Foram encontradas **zero repetições integrais excedentes e zero grupos com repetição das oito dimensões**, nos oito arquivos. Como o ano foi validado contra o respectivo arquivo e integra a chave, essa conferência também cobre a possibilidade de repetição entre anos. Os resultados por ano constam em `Dimensoes`; nenhuma ocorrência foi excluída automaticamente. A conclusão se refere à igualdade de valores após a conversão validada das medidas, não à identidade byte a byte de linhas com formatações diferentes.

**Correspondências e inconsistências.** Os códigos observados de NCM, país, UF e URF encontraram os respectivos cadastros diretos. No vínculo secundário NCM–SH6, sete registros ficaram sem correspondência, somando US$ 12.396, em 2025–2026. Foram preservados e detalhados na investigação SH. Correspondência sintática não comprova a vigência histórica do código ou da descrição. `CO_VIA` e `CO_UNID` têm formato validado, mas não se deve afirmar que foram conciliados com cadastros oficiais específicos não fornecidos.

### 4.2 Estatística descritiva

O diagnóstico complementar calcula, para `VL_FOB` e `KG_LIQUIDO`, por ano: número de registros, soma, mínimo, Q1, mediana, Q3, máximo, média, desvio-padrão com divisor `n−1`, número de zeros e contagens além dos limites de Tukey. Os quantis utilizam todos os valores, com interpolação linear (`numpy.quantile`, `method='linear'`), sem amostragem. `QT_ESTAT` é descrita por ano e código de unidade, nunca por uma média global entre unidades diferentes. Mesmo dentro de uma unidade, os produtos não formam necessariamente uma cesta homogênea.

Os resultados completos estão na aba `Descritiva` de `diagnostico_exploratorio.xlsx`, com 118 combinações de ano, variável e unidade. São estatísticas de registros, não de empresas ou transações, e não há inferência amostral implícita no uso do desvio-padrão. Cada ano utiliza seus meses disponíveis: os diagnósticos de 2026 não devem ser apresentados como comparação entre anos completos.

**Exemplo de distribuição do FOB por registro — US$ nominais:**

| Estatística | 2019, jan–dez | 2026, jan–nov |
|---|---:|---:|
| Mínimo | 0 | 0 |
| Primeiro quartil (Q1) | 88,00 | 92,00 |
| Mediana | 783,00 | 818,00 |
| Terceiro quartil (Q3) | 11.088,75 | 12.377,00 |
| Média | 158.721,60 | 228.335,80 |
| Desvio-padrão (n−1) | 3.830.163,93 | 5.626.950,56 |
| Máximo | 1.193.313.692 | 1.332.563.433 |
| Registros acima do limite superior de Tukey | 242.876 | 279.195 |

*Fonte: processamento integral pelo script 04; valores arredondados apenas na apresentação. As coberturas diferentes estão explicitadas: a tabela caracteriza as distribuições recebidas, não estima crescimento comparável.*

Em ambos os recortes, a média muito superior à mediana, os máximos elevados e o grande desvio-padrão evidenciam forte assimetria à direita. A média isolada não caracteriza adequadamente um registro típico. Os numerosos valores acima do limite de Tukey reforçam que essa regra não deve ser usada como autorização para excluir exportações: ela sinaliza observações em uma distribuição heterogênea e assimétrica, não comprova erros.

Para massa, a mediana foi de 42 kg em 2019 e 38 kg no arquivo parcial de 2026, enquanto as médias foram de aproximadamente 486.736 kg e 510.856 kg. Também há forte assimetria nessa medida. Esses números não representam o tamanho médio de uma operação individual. O maior registro FOB de 2019 corresponde a NCM `26011100`, destino `160`, em julho, com US$ 1.193.313.692 e 15.465.749.000 kg; seu contexto está disponível em `Maiores_registros`. Ser extremo não certifica erro nem comprova sua correção econômica: uma investigação externa é necessária antes de qualquer correção.

**Interpretação econômica dos agregados já calculados.** Em janeiro–novembro, o total FOB passou de US$ 202,66 bilhões em 2019 para US$ 356,75 bilhões em 2026. O CR5 dos destinos passou de 52,01% para 49,16%, enquanto o CR5 dos SH4 passou de 39,65% para 44,56%. Assim, a redução da concentração entre destinos nos extremos coexistiu com aumento entre categorias de produtos. Esses indicadores agregados não substituem a descrição da distribuição dos registros e não identificam causalidade. Os detalhes, inclusive trajetórias não monotônicas, estão no notebook 03.

**Valores extremos não são automaticamente erros.** O script calcula `IQR = Q3−Q1` e sinaliza valores estritamente abaixo de `Q1−1,5×IQR` ou acima de `Q3+1,5×IQR`, separadamente por ano, variável e unidade aplicável. A regra serve para triagem, não para excluir observações. Uma cauda superior extensa pode refletir assimetria legítima e a heterogeneidade dos registros. A aba `Maiores_registros` identifica os cinco maiores valores por ano de FOB e massa com seu contexto; os limites e as contagens constam em `Descritiva`. Não foram aplicadas remoção automática de extremos, winsorização ou transformação logarítmica dos valores usados nos indicadores.

## 5. Pré-processamento e decisões

### 5.1 Plano e prevenção de vazamentos

O pré-processamento foi orientado pelos diagnósticos de estrutura, cobertura, formatos, medidas e correspondências. **Verificação não é transformação:** contar ausências, sinalizar repetições e localizar extremos não altera a base; excluir, imputar, deduplicar, substituir ou limitar valores altera o conjunto e exige justificativa própria.

| Diagnóstico/necessidade | Decisão adotada | Justificativa e limite |
|---|---|---|
| Zeros à esquerda | Preservar os códigos textuais | Evitar alterar identificadores e chaves. |
| Medidas lidas como texto | Validar e converter para `int64` | Possibilitar somas sem coerção silenciosa de valores inválidos. |
| Base de grande dimensão | Processar em blocos | Limitar memória, sem amostragem ou perda de registros. |
| FOB zero | Manter os registros | Zero não prova ausência ou erro; influencia contagens, embora não acrescente FOB. |
| Pendências SH6 | Manter e sinalizar os sete registros | Não inventar correspondências nem perder valor exportado. |
| Análise por produtos | Derivar SH2/SH4 dos prefixos NCM | Agregação estrutural; harmonização histórica segue pendente. |
| Cobertura parcial de 2026 | Usar jan–nov nas comparações anuais de concentração | Evitar comparar 11 e 12 meses diretamente. |
| Contribuições 2020–2019 | Usar jan–dez nos dois anos | Comparar intervalos equivalentes nesta decomposição específica. |
| Resumo de subperíodos | Calcular razões de somas de FOB | Evitar médias anuais simples sem ponderação pelo valor. |
| Repetições e valores extremos | Diagnosticar sem exclusão automática | Diferenciar sinalização estatística de erro confirmado. |

A organização e a rastreabilidade estão implementadas: o script 01 separa funções de leitura, validação e agregação; o notebook 03 explicita os recortes e as transformações derivadas; a investigação SH sinaliza as correspondências pendentes; e o script 04 complementa o diagnóstico sem corrigir os registros. A conversão de tipos ocorre após a validação e é uma transformação de representação, não uma correção dos valores publicados.

### 5.2 Por que não há divisão em treino e teste

O estudo é descritivo e não treina modelos para prever observações futuras. Por isso, **não se aplica divisão em treinamento, validação e teste**: os subperíodos 2019–2022 e 2023–2026 são recortes de descrição, não conjuntos de aprendizagem. Os quantis do diagnóstico não foram aprendidos para transformar um conjunto de teste; servem apenas para descrever os registros da respectiva janela.

Há, entretanto, cuidados contra interpretação retrospectiva inadequada. As trajetórias acompanham cinco líderes fixados em 2019; os rankings de 2026 descrevem o próprio ano; e o mapa de calor seleciona dez SH4 pelo FOB somado de toda a janela comum. Essa última seleção é retrospectiva, não demonstra previsão e não pode ser apresentada como se os líderes fossem conhecidos em 2019.

Se futuramente houver finalidade preditiva, a divisão deverá anteceder o aprendizado de parâmetros de imputação, escalonamento, seleção de variáveis e tratamento de extremos. Será necessário respeitar o tempo e definir a separação de grupos conforme a pergunta: compartilhar um destino ou produto entre treino e teste não é sempre indevido, mas pode invalidar uma avaliação de generalização para grupos inéditos. Isso exigirá outro desenho, não implementado aqui.

### 5.3 Visões dos dados preservadas

| Visão | Conteúdo e finalidade |
|---|---|
| Original | Os 15 CSVs recebidos, sem alteração. |
| Validação | Contagens, formatos, cobertura e correspondências; sem correções silenciosas. |
| Diagnóstico por registro | Estatísticas e qualidade de todos os registros de cada arquivo anual; 2026 parcial. |
| Analítica disponível | Totais mensais e anuais de todos os meses presentes, com identificação das coberturas diferentes. |
| Temporal comparável | Janeiro–novembro em todos os anos, para participações e concentração. |
| Subperíodos | Janeiro–novembro de cada ano: 44 meses em cada grupo; participações por razões de somas. |
| Contribuições 2020–2019 | Janeiro–dezembro dos dois anos, para decompor a variação por SH4. |

As visões são geradas pelo código, sem substituir as entradas e sem exigir um CSV consolidado. Nem toda visão corresponde a uma cópia física dos microdados: algumas são filtros e agregações em memória, exportados como tabelas de resultados.

### 5.4 Conferências de conservação e limites

Foram verificadas a igualdade entre contagens mensais e anuais na validação, a conservação do FOB mensal nas agregações por país/SH2/SH4, a soma das participações na janela comum e a recomposição da variação de 2020 pela soma das contribuições SH4. Os sete registros com pendência foram mantidos nos totais. Os notebooks e o diagnóstico complementar conferem hashes das entradas antes e depois do processamento; isso verifica preservação, não autenticidade externa dos dados.

CR5/CR10 e HHI são calculados sobre as participações da própria janela. Para um subperíodo P, `p(i,P) = Σ FOB(i,t) / Σ FOB(total,t)`, equivalente à média das participações anuais ponderada pelo FOB total de cada ano; não se usa a média dos HHI anuais. As referências metodológicas já registradas no projeto incluem Reis e Farole (2012), DOI `10.1596/978-0-8213-8937-9`, e Kvålseth (2022), DOI `10.1371/journal.pone.0264613`. A escolha de meses equivalentes e a regra específica de agregação pertencem ao desenho deste estudo, não a recomendações bibliográficas presumidas.

**Pendências externas e de revisão:** conciliar os totais com a fonte e sua versão; obter datas de extração; verificar nomenclaturas, descrições e concordâncias históricas; ampliar o diálogo com estudos empíricos brasileiros; e concluir a revisão científica pelo autor. Nenhuma dessas pendências é resolvida apenas pela consistência interna do código.

## Referências bibliográficas e fonte dos dados

- BRASIL. Ministério da Economia. Secretaria de Comércio Exterior. *Manual de utilização dos dados estatísticos do comércio exterior brasileiro*. Versão 1.1. Brasília, 2 abr. 2020. Disponível em: https://balanca.mdic.gov.br/balanca/manual/Manual.pdf. Acesso em: 12 dez. 2026. **Uso neste projeto:** metodologia oficial e ressalvas sobre os registros com FOB zero.
- BRASIL. Ministério do Desenvolvimento, Indústria, Comércio e Serviços (MDIC). *Estatísticas de comércio exterior em dados abertos*. Disponível em: https://www.gov.br/mdic/pt-br/assuntos/comercio-exterior/estatisticas/base-de-dados-bruta. Acesso em: 12 dez. 2026. **Uso neste projeto:** fonte institucional dos arquivos detalhados de exportação e das tabelas de códigos. A data de extração dos 15 arquivos específicos utilizados ainda não foi identificada.
- KVÅLSETH, Tarald O. Measurement of market (industry) concentration based on value validity. *PLOS ONE*, v. 17, n. 7, e0264613, 2022. DOI: https://doi.org/10.1371/journal.pone.0264613. **Uso neste projeto:** definições e limites interpretativos de CR e HHI; o artigo discute concentração de empresas, enquanto aqui as participações representam destinos e produtos, não firmas.
- REIS, José Guilherme; FAROLE, Thomas. *Trade Competitiveness Diagnostic Toolkit*. Washington, DC: World Bank, 2012. DOI: https://doi.org/10.1596/978-0-8213-8937-9. **Uso neste projeto:** referência metodológica geral para descrever desempenho e diversificação das exportações, não fonte dos resultados numéricos desta análise.

Os totais, índices e gráficos apresentados no projeto são resultados do processamento dos CSVs utilizados; estas referências não certificam a completude ou a harmonização histórica dos arquivos.
