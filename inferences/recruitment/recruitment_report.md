# Recrutamento de missionários no Répertoire de Dehergne

Gerado por `build_recruitment_tables.py`. População: 984 entradas principais
(`groupname='n'`); 942 com nacionalidade registada.

## Decisões

- **Períodos**: 1552-1610 (fundação → Pequim/Ricci); 1611-1644 (Pequim → fim dos Ming);
  1645-1687 (Qing → chegada dos franceses); 1688-1724 (missão francesa → expulsão de Yongzheng);
  1725-1800 (supressão e depois).
- **Vocações** (T1A): todos os registos, datados pela entrada na Companhia.
- **Missionários** (T1B/T1C): só quem tem presença **confirmada** na China, datados pela 1.ª presença.
  `in_china` inclui Macau; `in_mainland` exclui Macau. Quem tem apenas `partida/China`
  (partiu, mas não há prova de chegada) é contado à parte em T1B2.
- **Portugal**: 346 pessoas (35.2% do total); **243 na China confirmada**
  (36.9% dos 658 confirmados; 70.2%
  dos portugueses). Na China continental: 175 (33.6%
  dos continentais; 50.6% dos portugueses). Incluindo os 3
  portugueses só com `partida`: 246 na China (versão larga).

## T1A. Nacionalidade das vocações por período (todos os registos)

A faixa 1552-1610 inclui 15 entradas anteriores a 1552 (primeira geração,
activa a partir de 1552). A coluna "Sem data" são pessoas sem data de entrada,
embarque ou primeira presença na China.

| Período   |   Portugal |   França |   China |   Itália |   Espanha |   Alemanha/Áustria/Boémia |   Bélgica/Flandres/Holanda |   Outros |   (sem nacionalidade) |   Total |   % Portugal |
|:----------|-----------:|---------:|--------:|---------:|----------:|--------------------------:|---------------------------:|---------:|----------------------:|--------:|-------------:|
| 1552-1610 |         84 |        2 |      18 |       26 |        23 |                         2 |                          8 |        3 |                     4 |     170 |         49.4 |
| 1611-1644 |         45 |       22 |      19 |       27 |         2 |                        11 |                         15 |        9 |                     2 |     152 |         29.6 |
| 1645-1687 |         77 |       75 |      28 |       33 |         5 |                        16 |                         12 |       11 |                     5 |     262 |         29.4 |
| 1688-1724 |         64 |       33 |      10 |       19 |         1 |                        17 |                          3 |        1 |                     5 |     153 |         41.8 |
| 1725-1800 |         72 |       30 |      51 |        6 |         0 |                        18 |                          0 |        6 |                     7 |     190 |         37.9 |
| Sem data  |          4 |        6 |      20 |        2 |         3 |                         0 |                          0 |        3 |                    19 |      57 |          7   |
| Total     |        346 |      168 |     146 |      113 |        34 |                        64 |                         38 |       33 |                    42 |     984 |         35.2 |

## T1B. Nacionalidade dos missionários na China, incluindo Macau (por 1.ª presença)

Presença **confirmada**: `estadia`, `chegada`, `morte`, `jesuita-votos-local`,
`jesuita-ordenacao-padre`, `residencia`, `trajeto`. Exclui `partida` (destino de uma
jornada, não prova de chegada). Um caso com primeira presença em 1805 (Grassi) é
contado em 1725-1800.

| Período   |   Portugal |   França |   China |   Itália |   Espanha |   Alemanha/Áustria/Boémia |   Bélgica/Flandres/Holanda |   Outros |   (sem nacionalidade) |   Total |   % Portugal |
|:----------|-----------:|---------:|--------:|---------:|----------:|--------------------------:|---------------------------:|---------:|----------------------:|--------:|-------------:|
| 1552-1610 |         49 |        0 |       6 |       20 |        18 |                         0 |                          2 |        1 |                     3 |      99 |         49.5 |
| 1611-1644 |         34 |        5 |      13 |       11 |         1 |                         4 |                          2 |        7 |                     2 |      79 |         43   |
| 1645-1687 |         51 |       19 |      15 |       19 |         4 |                         8 |                         11 |        4 |                     4 |     135 |         37.8 |
| 1688-1724 |         58 |       48 |      14 |       26 |         1 |                        11 |                          4 |        4 |                     5 |     171 |         33.9 |
| 1725-1800 |         48 |       37 |      43 |        6 |         0 |                        20 |                          0 |        3 |                     6 |     163 |         29.4 |
| Sem data  |          3 |        1 |       3 |        1 |         0 |                         1 |                          0 |        1 |                     1 |      11 |         27.3 |
| Total     |        243 |      110 |      94 |       83 |        24 |                        44 |                         19 |       20 |                    21 |     658 |         36.9 |

## T1B2. Só `partida` para a China (evidência fraca, por confirmar)

| Período   |   Portugal |   França |   China |   Itália |   Espanha |   Alemanha/Áustria/Boémia |   Bélgica/Flandres/Holanda |   Outros |   (sem nacionalidade) |   Total | % Portugal         |
|:----------|-----------:|---------:|--------:|---------:|----------:|--------------------------:|---------------------------:|---------:|----------------------:|--------:|:-------------------|
| 1552-1610 |          0 |        0 |       0 |        0 |         0 |                         0 |                          0 |        0 |                     0 |       0 | —                  |
| 1611-1644 |          0 |        0 |       0 |        0 |         0 |                         0 |                          1 |        0 |                     0 |       1 | 0.0                |
| 1645-1687 |          0 |        3 |       0 |        1 |         0 |                         1 |                          0 |        1 |                     0 |       6 | 0.0                |
| 1688-1724 |          2 |        8 |       0 |        0 |         0 |                         1 |                          2 |        2 |                     0 |      15 | 13.333333333333334 |
| 1725-1800 |          1 |        0 |       0 |        1 |         0 |                         0 |                          0 |        1 |                     0 |       3 | 33.33333333333333  |
| Sem data  |          0 |        1 |       0 |        0 |         0 |                         0 |                          0 |        1 |                     0 |       2 | 0.0                |
| Total     |          3 |       12 |       0 |        2 |         0 |                         2 |                          3 |        5 |                     0 |      27 | 11.1               |

## T1C. Nacionalidade dos missionários na China continental (por 1.ª presença)

| Período   |   Portugal |   França |   China |   Itália |   Espanha |   Alemanha/Áustria/Boémia |   Bélgica/Flandres/Holanda |   Outros |   (sem nacionalidade) |   Total |   % Portugal |
|:----------|-----------:|---------:|--------:|---------:|----------:|--------------------------:|---------------------------:|---------:|----------------------:|--------:|-------------:|
| 1552-1610 |         31 |        0 |       5 |       12 |        11 |                         0 |                          2 |        1 |                     1 |      63 |         49.2 |
| 1611-1644 |         23 |        5 |      10 |        8 |         1 |                         4 |                          2 |        5 |                     2 |      60 |         38.3 |
| 1645-1687 |         32 |       14 |       9 |       14 |         4 |                         6 |                          6 |        3 |                     3 |      91 |         35.2 |
| 1688-1724 |         47 |       48 |      13 |       24 |         1 |                        11 |                          4 |        4 |                     4 |     156 |         30.1 |
| 1725-1800 |         40 |       37 |      38 |        6 |         0 |                        16 |                          0 |        1 |                     5 |     143 |         28   |
| Sem data  |          2 |        1 |       2 |        0 |         0 |                         1 |                          0 |        1 |                     1 |       8 |         25   |
| Total     |        175 |      105 |      77 |       64 |        17 |                        38 |                         14 |       15 |                    16 |     521 |         33.6 |

## T2A. Noviciados portugueses — missionários portugueses, por período de entrada

**Nota institucional**: o Dehergne regista apenas o local "Lisboa". Em Lisboa houve
o noviciado da província (Monte Olivete) e o noviciado das missões em Arroios; o
Colégio de Santo Antão é o grande colégio, não necessariamente o noviciado. A
etiqueta "Lisboa (Santo Antão)" segue a designação pedida, mas o mapeamento
instituição↔noviciado deve ser confirmado com os catálogos.

| Período de entrada   |   Coimbra |   Lisboa (Santo Antão) |   Lisboa, Arroios |   Évora |   Fora de Portugal |   ? |   Sem registo |   Total |
|:---------------------|----------:|-----------------------:|------------------:|--------:|-------------------:|----:|--------------:|--------:|
| 1552-1610            |        38 |                      6 |                 0 |      16 |                 21 |   3 |             0 |      84 |
| 1611-1644            |        18 |                      8 |                 0 |       7 |                  4 |   8 |             0 |      45 |
| 1645-1687            |        29 |                     20 |                 0 |       8 |                  6 |  14 |             0 |      77 |
| 1688-1724            |        19 |                     25 |                 0 |       7 |                  1 |  12 |             0 |      64 |
| 1725-1800            |         7 |                     19 |                 1 |       3 |                  2 |  38 |             2 |      72 |
| Sem data             |         0 |                      0 |                 0 |       0 |                  0 |   3 |             1 |       4 |
| Total                |       111 |                     78 |                 1 |      41 |                 34 |  78 |             3 |     346 |

## T2B. Noviciados portugueses — missionários portugueses na China

| Período de entrada   |   Coimbra |   Lisboa (Santo Antão) |   Lisboa, Arroios |   Évora |   Fora de Portugal |   ? |   Sem registo |   Total |
|:---------------------|----------:|-----------------------:|------------------:|--------:|-------------------:|----:|--------------:|--------:|
| 1552-1610            |        32 |                      6 |                 0 |      15 |                 17 |   3 |             0 |      73 |
| 1611-1644            |        13 |                      7 |                 0 |       5 |                  3 |   7 |             0 |      35 |
| 1645-1687            |        21 |                     15 |                 0 |       6 |                  2 |   8 |             0 |      52 |
| 1688-1724            |        17 |                     16 |                 0 |       4 |                  0 |   7 |             0 |      44 |
| 1725-1800            |         4 |                      7 |                 1 |       2 |                  2 |  21 |             0 |      37 |
| Sem data             |         0 |                      0 |                 0 |       0 |                  0 |   2 |             0 |       2 |
| Total                |        87 |                     51 |                 1 |      32 |                 24 |  48 |             0 |     243 |

## T2C. Entradas nos noviciados portugueses (todas as nacionalidades)

| Período de entrada   |   Coimbra |   Lisboa (Santo Antão) |   Lisboa, Arroios |   Évora |   Fora de Portugal |   ? |   Sem registo |   Total |
|:---------------------|----------:|-----------------------:|------------------:|--------:|-------------------:|----:|--------------:|--------:|
| 1552-1610            |        39 |                      6 |                 0 |      16 |                  0 |   0 |             0 |      61 |
| 1611-1644            |        19 |                      8 |                 0 |       7 |                  0 |   0 |             0 |      34 |
| 1645-1687            |        30 |                     23 |                 0 |       8 |                  0 |   0 |             0 |      61 |
| 1688-1724            |        19 |                     25 |                 0 |       7 |                  0 |   0 |             0 |      51 |
| 1725-1800            |         7 |                     19 |                 1 |       3 |                  0 |   0 |             0 |      30 |
| Sem data             |         0 |                      0 |                 0 |       0 |                  0 |   0 |             0 |       0 |
| Total                |       114 |                     81 |                 1 |      41 |                  0 |   0 |             0 |     237 |

## T3. Missionários por noviciado e dimensão do noviciado

| Noviciado            |   missionarios_china |   missionarios_continental |   entradas_registadas |   so_macau |   pct_do_total_china |   pct_dos_noviciados_conhecidos |   pct_entradas_que_foram_china | dimensao_noviciado_externa   | missionarios_por_100_novicos   |
|:---------------------|---------------------:|---------------------------:|----------------------:|-----------:|---------------------:|--------------------------------:|-------------------------------:|:-----------------------------|:-------------------------------|
| Coimbra              |                   87 |                         61 |                   111 |         26 |                 35.8 |                            50.9 |                           78.4 | <NA>                         | <NA>                           |
| Lisboa (Santo Antão) |                   51 |                         44 |                    78 |          7 |                 21   |                            29.8 |                           65.4 | <NA>                         | <NA>                           |
| Lisboa, Arroios      |                    1 |                          1 |                     1 |          0 |                  0.4 |                             0.6 |                          100   | <NA>                         | <NA>                           |
| Évora                |                   32 |                         20 |                    41 |         12 |                 13.2 |                            18.7 |                           78   | <NA>                         | <NA>                           |

**Atenção**: a base não contém a dimensão (número de noviços) dos noviciados. As colunas
`dimensao_noviciado_externa` e `missionarios_por_100_novicos` têm de ser preenchidas com
fontes externas (catálogos da Assistência Portuguesa, visitas, etc.). `entradas_registadas`
é apenas o número de pessoas que o Dehergne regista para cada noviciado — um limite inferior,
não a dimensão do noviciado.

## Resumo

|    | indicador                                              | valor   |
|---:|:-------------------------------------------------------|:--------|
|  0 | Entradas principais (groupname='n')                    | 984     |
|  1 | Com nacionalidade registada                            | 942     |
|  2 | Portugal (nacionalidade)                               | 346     |
|  3 | Portugal / total                                       | 35.2%   |
|  4 | Com presença confirmada na China (inclui Macau)        | 658     |
|  5 | Com presença na China, incluindo 'partida' sem chegada | 685     |
|  6 | Só 'partida' para a China (por confirmar)              | 27      |
|  7 | Portugal na China confirmada / Portugal                | 70.2%   |
|  8 | Portugal na China confirmada / total confirmado        | 36.9%   |
|  9 | Com presença confirmada na China continental           | 521     |
| 10 | Portugal continental / Portugal                        | 50.6%   |
| 11 | Só Macau (confirmado)                                  | 137     |
| 12 | Portugal só Macau                                      | 68      |
| 13 | Sem presença confirmada na China                       | 326     |
| 14 | Sem qualquer evidência de China (nem 'partida')        | 299     |
| 15 | Portugal sem presença confirmada na China              | 103     |
| 16 | Sem nacionalidade                                      | 42      |
| 17 | Sem data para o período de vocação                     | 57      |

## Metodologia

|    | item                 | definição                                                                                                                                                            |
|---:|:---------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | População            | Entradas principais do Répertoire (groupname='n', 984 pessoas); exclui referido$.                                                                                    |
|  1 | Vocação              | Pessoa datada pelo ano de jesuita-entrada; sem data, embarque; sem este, 1.ª presença na China.                                                                      |
|  2 | Missionário na China | Presença confirmada num lugar da China (estadia, chegada, morte, votos, ordenação, residência, trajeto). 'Partida' é contada à parte (T1B2).                         |
|  3 | Macau                | Incluído em 'China' (P17 = People's Republic of China); 'continental' exclui topónimos Macau/Macao.                                                                  |
|  4 | Períodos             | 1552-1610; 1611-1644; 1645-1687; 1688-1724; 1725-1800.                                                                                                               |
|  5 | T1A                  | Vocações: todos os registos, por ano de entrada na Companhia.                                                                                                        |
|  6 | T1B/T1C              | Missionários: só os que estiveram na China, por 1.ª presença documentada.                                                                                            |
|  7 | T2                   | Noviciados: Coimbra, Lisboa (Santo Antão), Lisboa/Arroios, Évora; separa 'Fora de Portugal', '?' e 'Sem registo'. Dehergne só diz 'Lisboa': confirmar a instituição. |
|  8 | T3                   | Missionários por noviciado vs. entradas registadas. A dimensão real do noviciado NÃO existe na base: coluna a preencher com fontes externas.                         |
|  9 | Fonte                | Dehergne, Répertoire des Jésuites de Chine (1973), base Timelink do projecto.                                                                                        |
| 10 | Cache Wikidata       | inferences/wikidata-references/locations_wikidata_info.xlsx (P17).                                                                                                   |
| 11 | Limitação            | A amostra Dehergne é enviesada para a China; 'entradas registadas' é um limite inferior da dimensão do noviciado, não a sua dimensão real.                           |
