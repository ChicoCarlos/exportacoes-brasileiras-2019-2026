# Exportações brasileiras por período: projeto para colaboração científica

**Responsável e autor humano confirmado:** Francisco Carlos Lourenço da S. Almeida  
**Vínculo acadêmico informado:** Curso de Pós-graduação em Ciência de Dados e IA — Pontifícia Universidade Católica do Rio de Janeiro (PUC-Rio).  
**Assistência de IA:** - Sim.  
**Situação:** texto preparado para revisão e divulgação pelo autor no site Acedemia Co-scientist; não equivale a uma publicação no GitHub ou em periódico. O vínculo discente não implica endosso institucional ao projeto.

## Apresentação

O projeto “Exportações brasileiras por período: avaliação por valor financeiro, país de destino e categoria de produtos” investiga a evolução do valor FOB nominal das exportações de mercadorias nos arquivos de 2019–2026 fornecidos pelo autor, com origem declarada no MDIC/Comex Stat. A análise é descritiva e exploratória. O período de 2026 contém janeiro–novembro; sua cobertura é tratada separadamente dos anos com os 12 meses presentes.

As perguntas centrais são como a concentração dos destinos evoluiu no período e quais mudanças ocorreram na concentração e na composição dos produtos. O estudo também compara 2020 com 2019 e apresenta os subperíodos 2019–2022 e 2023–2026 como recortes descritivos. Essas comparações não identificam efeitos causais da pandemia ou de governos.

## O que já foi produzido

O pacote completo para reprodução local reúne os 15 CSVs recebidos, dois scripts de processamento — validação inicial e diagnóstico exploratório —, um lançador de execução, dois notebooks executados e quatro planilhas. O repositório GitHub contém o código, a documentação e os resultados, mas não inclui os CSVs brutos. Sete conjuntos de figuras descrevem a série mensal e os totais disponíveis, os acumulados comparáveis, os destinos líderes, os indicadores CR5/CR10/HHI, os principais SH2/SH4, a composição dos produtos líderes e as contribuições dos SH4 para a variação de 2020 contra 2019.

O processamento cobre 12.153.471 registros. Os arquivos originais foram preservados, inclusive os registros com FOB zero. Sete ocorrências com pendência de correspondência SH6, somando US$ 12.396, foram mantidas. As agregações por destino, SH2 e SH4 conservam o valor FOB total de cada mês. Os notebooks registram hashes das entradas e versões das bibliotecas.

Na comparação janeiro–novembro, o CR5 dos destinos passou de 52,01% em 2019 para 49,16% em 2026. Na classificação estrutural SH4 utilizada, o CR5 dos produtos passou de 39,65% para 44,56%. Esses resultados são condicionais aos arquivos recebidos e à classificação adotada: os totais não foram conciliados externamente e as nomenclaturas ainda não foram harmonizadas historicamente.

## Convite à colaboração

Convidam-se pesquisadores interessados em comércio exterior, estatística aplicada e ciência de dados a contribuir para as etapas abaixo. Não é necessário assumir que os resultados atuais estejam definitivamente validados para participar da revisão.

| Frente de contribuição | Trabalho esperado | Entrega verificável |
|---|---|---|
| Conciliação com a fonte | Comparar os totais mensais com uma extração oficial de mesmo recorte e registrar sua data | Quadro de diferenças, critérios de comparação e explicações documentadas |
| Classificação histórica | Verificar vigência de códigos, descrições oficiais e concordâncias entre versões da nomenclatura | Correspondências com fonte e data, além da avaliação do impacto nas séries |
| Revisão do processamento | Reproduzir a execução, testar os controles e examinar o tratamento de chaves e zeros | Relato de reprodução e alterações de código justificadas |
| Aprofundamento de H1/H2 | Investigar cruzamentos país–produto e sensibilidade das concentrações às escolhas analíticas | Tabelas, código comentado e interpretação compatível com as limitações |
| Fundamentação e redação | Selecionar literatura pertinente e revisar a discussão dos achados | Síntese bibliográfica com referências verificadas e revisões rastreáveis |

## Como participar

O repositório está disponível em https://github.com/ChicoCarlos/exportacoes-brasileiras-2019-2026. As propostas de colaboração podem ser apresentadas por issues e pull requests. Cada proposta deverá informar a pergunta abordada, os arquivos utilizados e os critérios de validação. Alterações metodológicas deverão preservar a rastreabilidade dos dados e identificar o efeito sobre os resultados anteriores.

Repositório e canal para propostas de colaboração: https://github.com/ChicoCarlos/exportacoes-brasileiras-2019-2026. Utilize as issues para apresentar sugestões, dúvidas ou propostas de contribuição.

O arquivo ZIP contém o conjunto completo para reprodução local. O `.gitignore` exclui os dados brutos do versionamento; quem acessar somente o GitHub precisará obter os CSVs e disponibilizá-los na pasta indicada no README. Uma nova extração do MDIC pode divergir da utilizada neste projeto. O acesso público ao código, a redistribuição dos dados e a licença devem ser definidos e conferidos pelo autor antes da divulgação.

## Participação, créditos e autoria

Francisco Carlos Lourenço da S. Almeida é o autor humano confirmado nesta etapa. Novas contribuições deverão ser registradas e discutidas antes da definição de eventual coautoria. O convite não promete coautoria automática por adesão, acesso aos arquivos ou manifestação de interesse. A ordem e as responsabilidades dos autores deverão ser acordadas caso haja ingresso de colaboradores e antes de uma submissão.

O Academia Co-scientist foi utilizado como ferramenta de inteligência artificial no apoio à programação, à análise descritiva dos dados e à organização do projeto. A ferramenta não é apresentada como autora acadêmica. A revisão final, a aprovação do conteúdo e a responsabilidade pelo trabalho cabem ao autor humano; a declaração não afirma que essa revisão final já tenha sido concluída.

## Condições antes de conclusões definitivas

Permanecem pendentes a conciliação dos totais e da completude mensal com a fonte, a identificação das datas de extração e a validação histórica das classificações. A minuta do artigo é uma base de trabalho, não um manuscrito submetido, aceito ou publicado. Não se devem converter os contrastes descritivos em afirmações de causalidade ou tratar diferenças de códigos como aparecimento ou desaparecimento de produtos sem a verificação correspondente.
