# Portugal-China

**Missionários entrados na Companhia de Jesus em Portugal com atividade na China**
(Répertoire de Dehergne, 1542-1800) — lista cronológica, biografias breves e
referências do arquivo (pha view).

*Nota preparada a 29 de Novembro de 2026 · base: `database/sqlite/dehergne_repertoire_mbook_air.sqlite`
(importação de 28-XI-2026, commit `71548152`) confrontada com os `.cli` actuais de `sources/`,
incluindo as correcções de naturalidade ainda não importadas (28-29-XI-2026).*

---

## 1. O que está aqui

Esta nota alarga a [`../coimbra-china/coimbra-china.md`](../coimbra-china/coimbra-china.md)
— que tratava só os entrados em **Coimbra** — a **todas as casas de Portugal**: Coimbra,
Lisboa (incluindo a Casa de Provação de Arroios), Évora e os poucos casos em que a notícia
só diz «em Portugal».

| | pessoas |
|---|---:|
| entradas na Companhia em Portugal (base actual) | **240** |
| — Coimbra | 114 |
| — Lisboa (com Arroios) | 83 |
| — Évora | 41 |
| — «em Portugal», sem casa indicada | 2 |
| **com presença documentada em China continental** | **131** ← esta lista |
| — só Macau (porto, colégio, seminário, procuradoria) | 43 |
| — sem qualquer presença na China (Índia, Japão, Europa, viagem) | 66 |

Além destes, há **50 missionários portugueses com presença em China continental** que
**não entraram em Portugal**: **34** com o **lugar de entrada desconhecido** (`E. ?` —
apêndice **B.1**) e **16** que entraram **fora de Portugal** (Goa 10, Macau 3, Japão 2,
Índia 1 — apêndice **B.2**), todos com biografia e fontes. Com eles, os portugueses com
presença continental na China são **176** (125 nesta lista + 50 no apêndice B + Manuel de Sá,
no apêndice A).

Os 131 estão ordenados pela **data de entrada** na Companhia (E.), com a casa de entrada
indicada. O critério de «atividade na China» é o da nota irmã: lugar documentado em
**China continental** (ver §2); Macau é contado à parte (apêndice A).

**Símbolo †** — evidência fina: uma única menção, uma passagem ou uma morte em trânsito,
sem estadia documentada. Estes casos entram na lista por terem lugar (nomeado) em China
continental, mas a biografia diz o que a fonte permite.

## 2. Método

1. **População.** Pessoas com atributo `jesuita-entrada` cujo valor é uma casa de
   Portugal — `Coimbra`, `Lisboa`, `Lisboa, Arroios`, `Évora` — ou `Portugal` (sem casa),
   resolvidas pelo `@wikidata` do atributo para o país Portugal, com recurso ao nome
   quando não há Q-id. Excluem-se os registos `referido` (homónimos e remissões), que não
   são pessoas deste universo: 250 registos → **240 pessoas**.
2. **Presença na China.** Atributos de presença (`estadia`, `chegada`, `partida`, `morte`,
   `residencia`, `trajeto`) cujo lugar resolve, pelo `@wikidata` do próprio atributo, para
   **People's Republic of China / Qing / Ming / Yuan** (cache
   `inferences/wikidata-references/locations_wikidata_info.xlsx`), com recurso ao topónimo
   quando não há Q-id (`Cantão`, `Sungkiang`, `Shangchuan`…). Valores entre `[ ]`
   (`[No mar, a caminho da China]`, `[A caminho do Japão]`) nunca contam como presença.
   **Tibete fica de fora** (missão autónoma). **Macau** é contado à parte (apêndice A).
3. **Biografias.** Resumo em português da notícia de Dehergne (transcrita em
   `sources/dehergne-*.cli`, atributo `dehergne/obs`), confrontada com os atributos
   estruturados da base (datas, lugares, cargos, embarque/Wicki, morte). As dúvidas e
   correcções do próprio Dehergne são assinaladas; não se acrescenta informação que não
   esteja na notícia ou nos atributos.
4. **Referências.** Cada entrada remete para a **página da notícia** no visualizador do
   arquivo (pha view). O bloco *Fontes* reproduz as cotes que a notícia invoca (Lus. =
   ARSI Lusitania; JS = Jap. Sin.; DI = *Documenta Indica*; W = Wicki, *Liste der
   Jesuiten-Indienfahrer*; Pf. = Pfister) — é por aí que se segue o rasto documental de
   cada biografia.

> **Ligação ao arquivo.** Os links `p. N` abrem
> `http://127.0.0.1:8765/doc/<slug>/pN`. O visualizador é servido por `pha serve`
> (porta 8765; ver §8). O *slug* do *Répertoire* é
> `reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800`.

## 3. Nota sobre as fontes e a base

- **Os números de notícia impressos** no *Répertoire* têm duas gralhas conhecidas: na
  página 287 saltam de 771 para 712 e 713 (e 715), por **772, 773 e 775**; e na página 294
  a notícia de Manoel Soares vem numerada **197**, entre a 796 e a 798, por **797**. A
  transcrição do projecto usa os números lógicos (772: Feliciano da Silva; 773: Francisco
  da Silva I; 797: Manoel Soares).
- **Correcções recentes ao `.cli`** já reflectidas nesta nota: naturalidade de José de
  Sousa (**Murça**, não «Múrcia»), de Francisco Alberto, de Manuel da Mata e outros
  (ver o diff de `sources/dehergne-*.cli`, 28-29-XI-2026).
- **Lugares de entrada inferidos** pelo projecto `portugal-no-entry` (BNP Pombalina 231,
  catálogos ARSI Lus. 44-49) estão na base e portanto nesta lista; quando a notícia de
  Dehergne só dizia «E. <ano>», a entrada em Portugal vem desses veredictos (fichas em
  `../portugal-no-entry/`).
- **Dois casos de casa não nomeada**: Antonio Díaz (espanhol), «E. 1550 au Portugal» (DI
  VII, 76), e António Vaz, «E. 13 juin 1548 au Portugal» — o primeiro entra na lista, o
  segundo não teve presença chinesa.
- **Cotes ligadas ao arquivo.** Nas *Fontes* de cada biografia, as cotes de **W** (Wicki,
  *Liste der Jesuiten-Indienfahrer*), **Pf.** (Pfister, *Notices*) e **DI** (*Documenta
  Indica*) estão ligadas à **página correspondente** no visualizador (ex.: W 31 → p. 24 do
  doc 66; Pf. 12 → p. 51 do tomo I; DI III, 829 → p. 915). As cotes **Lus.** vão ao
  catálogo ARSI que contém o fólio: extracto no pha quando existe, senão o HTML do SSD
  ARSI. As restantes (JS, Goa, HS, SF, JA, AHU, SOCP) ficam como texto — ver a tabela do §7.

## 4. Resumo cronológico

| # | E. | Casa | Nome | Na China (primeiros lugares) | Pires | † |
|---:|---|---|---|---|---|---|
| 1 | 1542 (Goa 1548) | Coimbra | Pedro de Alcáçova | Shangchuan | — | † |
| 2 | 11-III-1543 | Coimbra | Belchior Nunes Barreto | Cantão, Kwangtung | 2 |  |
| 3 | 25-IV-1543 | Coimbra | Belchior Miguel Carneiro Leitão | Cantão | 9 |  |
| 4 | 25-I-1544 | Coimbra | Francisco Pérez | Cantão | 4° |  |
| 5 | 1546 | Lisboa | Baltasar Gago | Hainan | — |  |
| 6 | 1550 | Portugal | Antonio Díaz | Shangchuan | — |  |
| 7 | 3-I-1550 | Coimbra | Cristóvão da Costa | Cantão | — |  |
| 8 | 1-II-1551 | Lisboa | Manuel Teixeira | Cantão (feira), Lantao | 5° |  |
| 9 | 5-VIII-1557 | Coimbra | Amador da Costa | China | — | † |
| 10 | VI-1562 | Lisboa | Duarte de Sande | Chao-tcheou, Tchao-k'ing fou | 17 |  |
| 11 | 1566 | Lisboa | Diogo Pinto | Cantão | — |  |
| 12 | 28-XII-1568 | Coimbra | Rui Barreto | Fukien | — |  |
| 13 | 4-I-1576 | Coimbra | António de Almeida | Cantão, Kwangtung, (Residência de… | 16 |  |
| 14 | 30-XII-1576 | Évora | Manuel Dias, o Velho | Nanchang, Pequim | 20° |  |
| 15 | 1583 | Coimbra | João da Rocha | Changchow, Fukien, Chao-tcheou | 19° |  |
| 16 | 1584 | Coimbra | João Soeiro | Nanchang (Nan-tch'ang fou) | 18 |  |
| 17 | 14-I-1584 | Coimbra | André Palmeiro | Kiating, Pequim | 35 |  |
| 18 | 1588 | Coimbra | Pedro Ribeiro | Hangchow, Kiang-nan | 22° |  |
| 19 | III-1589 | Coimbra | Gaspar Ferreira | Cantão, Honan | 21° |  |
| 20 | 22-IV-1590 | Évora | Diego Gonçales | Fukien (Rio de… | — | † |
| 21 | 1592 | Évora | Jerónimo Rodrigues, júnior | Chao-tcheou, Nan-tch'ang fou | — |  |
| 22 | I-1593 | Évora | Pedro Marques, sénior | Hainan | — |  |
| 23 | 2-II-1593 | Coimbra | Manuel Dias, o Novo | Foochow fou, Fukien, Hangchow | 26° |  |
| 24 | 15-XII-1593 | Coimbra | Feliciano da Silva | Hangchow, Nanquim | 24, 55° |  |
| 25 | 1601 | Coimbra | Simão Antunes | Fukien (Rio de «Tchin… | — | † |
| 26 | 30-IV-1602 | Évora | Álvaro Semedo | Cantão, Hangchow | 27 |  |
| 27 | 12-XI-1602 | Évora | Domingos Pereira | China (rio Coam… | — | † |
| 28 | 1604 | Évora | Estêvão Coelho | China | 168 | † |
| 29 | 13-I-1606 | Coimbra | Simão da Cunha | Fukien, Hangchow | 36 |  |
| 30 | 1608 | Évora | João Fróis | Hangchow | 34 |  |
| 31 | 17-II-1608 | Évora | Rui de Figueiredo | Hangchow, Hukwang | — |  |
| 32 | 2-V-1608 | Lisboa | António de Gouveia | Cantão, Foochow (Fou-tcheou fou) | 45° |  |
| 33 | 1610 | Coimbra | Francisco Furtado | Hangchow, Kiating, Kiangnan | 29 |  |
| 34 | 24-II-1611 | Évora | António Francisco Cardim | Kwangtung | 33 |  |
| 35 | 9-I-1618 | Coimbra | Michel Trigault | Cantão, Kiangchow | — |  |
| 36 | 1621 | Lisboa | Inácio da Costa | Cantão, Foochow | 44 |  |
| 37 | 1622 | Lisboa | Francisco Pereira | Foochow, Fukien, Honan | 43 |  |
| 38 | 1625 | Coimbra | Gabriel de Magalhães | Chengdu, Sichuan, Hangchow | 48 |  |
| 39 | 1625 | Lisboa | Bartolomeu de Roboredo | Cantão | — |  |
| 40 | 1628 | Lisboa | José Estêvão de Almeida | Pequim, Puchow, Shansi | 47 |  |
| 41 | 10-V-1629 | Coimbra | Matias da Maia | Hainan, Kanchow (Kan-tcheou) do… | 53 |  |
| 42 | 1635 | Coimbra | Pedro Zuzarte | Cantão | — | † |
| 43 | 1635 | Lisboa | Miguel Barbosa | Golfo de Hainan | — | † |
| 44 | 1636 | Coimbra | Feliciano Pacheco | Cantão, Hwaian | 51° |  |
| 45 | 1637 | Coimbra | Gonçalo de Oliveira | Nanquim | 54° | † |
| 46 | 1638 | Coimbra | Manuel Jorge | Cantão, Hangchow | 50° |  |
| 47 | 1640 | Coimbra | André Ferrão | Foochow (Fou-tcheou fou,…, Hwaian (Houaingan fou),… | 60° |  |
| 48 | 20-XI-1643 | Évora | Aleixo Coelho | Cantão | 63 |  |
| 49 | 1647 | Lisboa | Manuel Carvalho | China/>16500420:<1665 | 167° | † |
| 50 | 1-II-1648 | Lisboa | Francisco Pimentel | Cantão, Pequim | — |  |
| 51 | 1649 | Coimbra | José de Magalhães | Cantão | 59° |  |
| 52 | 16-II-1649 | Évora | Baltasar Diego da Rocha | Cantão | 65 |  |
| 53 | 26-II-1650 | Lisboa | Francisco da Veiga | Hainan | 69° |  |
| 54 | 15-III-1654 | Lisboa | Diogo de Sotomaior | Cantão | 66° |  |
| 55 | 1655 | Coimbra | Manuel de Pereira | Shanghai | 67° |  |
| 56 | 23-II-1658 | Évora | Manuel Rodrigues | Nanquim, Pequim | 75° |  |
| 57 | 15-X-1659 | Coimbra | Simão Rodrigues | Foochow, Fukien, Foukien | 71° |  |
| 58 | 25-IX-1661 | Coimbra | Tomé (Sancho) Pereira | Pequim | 70° |  |
| 59 | 17-XII-1661 | Coimbra | José Monteiro | Cantão, Foochow (Fou-tcheou fou),… | 72 |  |
| 60 | 1665 | Lisboa | Nicolau da Fonseca | China | — | † |
| 61 | 28-X-1666 | Lisboa | Francisco Simões | Chengting (Tcheng-ting…, Kiang-nan | 79° |  |
| 62 | 19-III-1669 | Coimbra | António da Silva | Kiang-nan, Nanquim | 89 |  |
| 63 | 5-I-1672 | Évora | Pedro da Costa | China | — | † |
| 64 | 1673 | Lisboa | José de Almeida | Cantão, Hainan | 110° |  |
| 65 | III-1673 | Coimbra | José Soares | Grande Muralha da China, Pequim | 76 |  |
| 66 | 15-III-1673 | Coimbra | Manuel Mendes | Cantão, Kiangnan, Shanghai | 74 |  |
| 67 | 27-V-1677 | Coimbra | Francisco Pinto | Chan-tong, Chen-si | 82 |  |
| 68 | 1-VII-1677 | Coimbra | Miguel do Amaral | Chengting fou, Hopei, Fukien | 80° |  |
| 69 | 1678 | Coimbra | Joachim Calmes | Hainan, Kwangtung/>16840800:<1685 | — |  |
| 70 | 1678 | Coimbra | António Simões | Chengting (Tcheng-ting…, Nanchang | 73° | † |
| 71 | 11-II-1678 | Lisboa | Diogo Vidal | Cantão, Fatshan | 77 |  |
| 72 | 15-II-1678 | Coimbra | Manuel Osório | Kanchow, Kiangsi, Pequim | 81° |  |
| 73 | 18-II-1680 | Lisboa | Carlos de Resende | Chengting (Tcheng-ting…, Leao-tong | 96 |  |
| 74 | 24-III-1680 | Évora | João Pereira | Cantão, Hainan | 99° |  |
| 75 | 25-VIII-1680 | Lisboa | Luís de França | Tsinan fou, Shantung | 93 |  |
| 76 | 1681 | Coimbra | Inácio Lopes | China | — | † |
| 77 | 1681 | Coimbra | Francisco da Silva | Kiang-nan | 83° |  |
| 78 | 12-VI-1681 | Coimbra | António de Barros | Cantão, Pequim | 102 |  |
| 79 | 2-XI-1681 | Lisboa | António da Costa | Cham xo, Kanchow | 103° |  |
| 80 | 12-XI-1681 | Coimbra | João Baptista | Hangchow, Nankin [Nanjing],… | 87 |  |
| 81 | 4-II-1682 | Coimbra | Manuel da Mata | Cantão, Changshu (Tch'ang-chou) | 104 |  |
| 82 | 25-XII-1684 | Coimbra | António Lopes, júnior | China | — | † |
| 83 | 3-III-1686 | Coimbra | Leonardo Teixeira | China | 98° | † |
| 84 | 15-VI-1686 | Lisboa | Domingos Magalhães | Shanghai, Sungkiang | 108 |  |
| 85 | 26-III-1688 | Lisboa | João de Sá | Cantão, Foochow, Fukien | 97 |  |
| 86 | 14-I-1690 | Lisboa | José Pereira | Cantão, Fukien | — |  |
| 87 | 17-VII-1690 | Lisboa | João Duarte | Hukwang, Hunan | 111° |  |
| 88 | 28-II-1691 | Évora | Domingos de Brito | Cantão, Fatshan | — |  |
| 89 | 22-XI-1691 | Lisboa | Marcos Silveiro | Kweilin, Kouang-si, Pequim | 114° |  |
| 90 | 19-X-1692 | Coimbra | António de Magalhães | Pequim | 117 |  |
| 91 | 6-XI-1692 | Lisboa | Cristoforo Fiori | Pequim | — |  |
| 92 | 22-XII-1692 | Lisboa | João Francisco Cardoso | Kiangsi, Kwangsi | 120° |  |
| 93 | 10-III-1693 | Coimbra | Antão Dantas | Kwangtung, China | 107° |  |
| 94 | 20-III-1693 | Lisboa | António Ferreira | Cantão, Chinkiang (Tchen-kiang… | 116 |  |
| 95 | 24-VIII-1693 | Lisboa | Manuel Teles | Fatshan, Hainan | 115° |  |
| 96 | 30-X-1693 | Coimbra | Manuel Ribeiro, sénior | Cantão, Hainan | 105 |  |
| 97 | 30-I-1694 | Coimbra | Matias Rodrigues | China | 101 | † |
| 98 | 28-IV-1694 | Coimbra | José Simões | Lintsing, Nanchang | 118° |  |
| 99 | 25-VIII-1694 | Lisboa | Manuel de Sousa | Cantão, Chinkiang (Tchen-kiang) | 113 |  |
| 100 | 22-I-1698 | Lisboa | João Mourão | Cantão, Jehol | 112 |  |
| 101 | 24-IV-1699 | Coimbra | António de Melo | Hainan | 124° |  |
| 102 | 12-IX-1702 | Lisboa | Miguel Vieira | Pequim | 119 |  |
| 103 | 21-IX-1704 | Lisboa | Francisco Cordes | Cantão, Fatshan | 121° |  |
| 104 | 9-XI-1704 | Lisboa | Domingos Pinheiro | Pequim | 129 |  |
| 105 | 24-XII-1704 | Coimbra | Luís de Caldas | Cantão, Ganzhou, província de… | — |  |
| 106 | 30-XII-1704 | Coimbra | Manuel Pinto | Sungkiang (Song-kiang fou) | 126° |  |
| 107 | 9-II-1707 | Évora | Francisco da Costa | Cantão | 145 |  |
| 108 | 17-II-1707 | Coimbra | Caetano Lopes | Cantão, Kweilin, Kwangsi | 122° |  |
| 109 | 1-IX-1709 | Lisboa | Luís de Sequeira | Hou-kouang | 130° |  |
| 110 | 8-IX-1709 | Lisboa | Paulo de Mesquita | Pequim | 128° |  |
| 111 | 1-III-1710 | Coimbra | Francisco Alberto | Kweilin, Kwangsi, Limchow, Kwangtung | 125° |  |
| 112 | 12-II-1712 | Coimbra | Agostinho de Barros | China | — | † |
| 113 | 26-II-1712 | Coimbra | José de Sousa | China | — | † |
| 114 | 31-X-1712 | Coimbra | Policarpo de Sousa | Nanquim, Pequim | 131 |  |
| 115 | 15-VIII-1720 | Lisboa | Martim Correa | Cham-xo, Chang-hai | 132° |  |
| 116 | 1723 | Évora | Manuel de Aguiar | China | 139° |  |
| 117 | 2-IV-1724 | Lisboa | João de Barros | China | — | † |
| 118 | 2-IV-1724 | Coimbra | Manuel de Carvalho | China/>1750:<17620705 | — | † |
| 119 | 28-V-1725 | Coimbra | António Gomes | Kiangnan, Pequim | 141° |  |
| 120 | 1-V-1728 | Lisboa | Félix da Rocha | Dzungaria, Pequim | 136 |  |
| 121 | 31-VII-1729 | Évora | Manuel Viegas | Kiangnan | 152 |  |
| 122 | 3-V-1732 | Lisboa | João de Loureiro | Cantão | 163 |  |
| 123 | 22-III-1736 | Lisboa | Bartolomeu de Azevedo | Pequim | 143° |  |
| 124 | 24-III-1736 | Lisboa | António Pires | Kiang-nan | 149 |  |
| 125 | 19-V-1736 | Coimbra | Manuel da Motta | Hou-kouang, Hou-nan | 146 | † |
| 126 | 5-II-1738 | Lisboa | Dionísio Ferreira | Ko-li-tsem do Kiating,… | 144 |  |
| 127 | 4-VI-1739 | Lisboa (Arroios) | José de Espinha | Pequim | 148 |  |
| 128 | 27-IV-1742 | Coimbra | Inácio Pires | Fukien, Kiang-nan | 154 |  |
| 129 | 23-IV-1745 | Lisboa | André Rodrigues | Pequim | 162 |  |
| 130 | 23-II-1746 | Lisboa | José Bernardo de Almeida | Pequim | 161° |  |
| 131 | 5-IV-1746 | Évora | Manuel de Matos | Pequim | 150 |  |

**Coluna *Pires*.** N.º da entrada no *Catálogo dos padres jesuítas portugueses que
trabalharam na China* de Benjamim Videira Pires (1956), doc 340; **°** = correspondência
provável (sem confirmação pela naturalidade); **—** = não consta do Catálogo. O confronto
completo — 190 entradas, 101 correspondências, 58 entradas (57 pessoas) no Répertoire
mas fora desta lista e 31 sem correspondência — está em
[`../pires-1956/comparacao.md`](../pires-1956/comparacao.md).
---

## 5. Lista por ordem de embarque (ou de chegada)

A mesma população (131), ordenada pela **data de embarque** (atributo `embarque`, com o
navio e o número de Wicki). Note-se que o embarque registado é muitas vezes o da **viagem
para a Índia**, não uma viagem directa à China — a coluna *Chegada à China* mostra a
primeira data documentada no continente (`chegada`/`estadia`), que pode ser anos mais tarde.
Para quem **não tem data de embarque**, a ordem usa essa **primeira data na China**,
impressa a negrito. Quem não tem nem uma nem outra fica no fim. A coluna **§** remete para
a biografia na lista anterior.

| # | Embarque | Navio (W) | Chegada à China | Nome | Casa | § |
|---:|---|---|---|---|---|---|
| 1 | **8-IV-1546** | Flor de la Mar (W 9) | 29-VIII-1563 | Francisco Pérez | Coimbra | § 4 |
| 2 | **17-III-1548** | S. Pedro (W 19) | XI-1560 | Baltasar Gago | Lisboa | § 5 |
| 3 | **10-III-1551** | Esfera (W 31) | 1555 | Belchior Nunes Barreto | Coimbra | § 2 |
| 4 | **10-III-1551** | W 37 | 1575 | Cristóvão da Costa | Coimbra | § 7 |
| 5 | **10-III-1551** | Esfera (W 34) | 29-VII-1563 | Manuel Teixeira | Lisboa | § 8 |
| 6 | — | — | **1553** | Pedro de Alcáçova | Coimbra | § 1 |
| 7 | — | — | **1554** | Antonio Díaz | Portugal | § 6 |
| 8 | **1-IV-1555** | S. Filipe (W 47) | VI-1568 | Belchior Miguel Carneiro Leitão | Coimbra | § 3 |
| 9 | **7-III-1576** | Sta. Catarina (W 181) | 23-XI-1577 | Amador da Costa | Coimbra | § 9 |
| 10 | **7-III-1576** | Sta. Catarina (W 179) | 4-V-1596 | Diogo Pinto | Lisboa | § 11 |
| 11 | **24-III-1578** | S. Luís (W 196) | 31-VII-1585 | Duarte de Sande | Lisboa | § 10 |
| 12 | **4-IV-1579** | Chagas (W 206) | 1610 | Rui Barreto | Coimbra | § 12 |
| 13 | **10-IV-1584** | Relíquias (W 254) | 31-VII-1585 | António de Almeida | Coimbra | § 13 |
| 14 | **13-IV-1585** | Santiago (W 260) | 20-VII-1597 | Manuel Dias, o Velho | Évora | § 14 |
| 15 | **11-IV-1586** | W 287 | VII-1591 | João Soeiro | Coimbra | § 16 |
| 16 | **11-IV-1586** | W 290 | VIII-1591 | João da Rocha | Coimbra | § 15 |
| 17 | **4-IV-1593** | S. Bartolomeu (W 339) | II-1604 | Gaspar Ferreira | Coimbra | § 19 |
| 18 | **10-IV-1596** | Conceição (W 354) | 20-VII-1597 | Jerónimo Rodrigues, júnior | Évora | § 21 |
| 19 | **4-IV-1600** | S. João (W 419) | 1603 | Pedro Marques, sénior | Évora | § 22 |
| 20 | **4-IV-1600** | S. João (W 420) | 1604 | Pedro Ribeiro | Coimbra | § 18 |
| 21 | **11-IV-1601** | Santiago (W 427) | 1604 | Feliciano da Silva | Coimbra | § 24 |
| 22 | **11-IV-1601** | Santiago (W 426) | 1607 | Manuel Dias, o Novo | Coimbra | § 23 |
| 23 | **25-III-1602** | Nossa Senhora da Bigonha (W 477) | — | Simão Antunes | Coimbra | § 25 |
| 24 | **29-III-1608** | Nossa Senhora do Vencimento (W 544) | 1613 | Álvaro Semedo | Évora | § 26 |
| 25 | **23-III-1609** | Nossa Senhora de Jesus (W 564) | 1610 | Estêvão Coelho | Évora | § 28 |
| 26 | **21-IV-1617** | Nossa Senhora da Guia (W 625) | 18-VII-1626 | André Palmeiro | Coimbra | § 17 |
| 27 | **IV-1618** | Sto. Amaro (W 640) | 1623 | António Francisco Cardim | Évora | § 34 |
| 28 | **IV-1618** | S. Carlos (W 646) | 15-VII-1619 | Francisco Furtado | Coimbra | § 33 |
| 29 | **IV-1618** | S. Carlos (W 648) | 4-XI-1622 | João Fróis | Évora | § 30 |
| 30 | **IV-1618** | Sto. Amaro (W 637) | 22-VI-1622 | Rui de Figueiredo | Évora | § 31 |
| 31 | **16-IV-1618** | S. Carlos (W 647) | 1624 | Simão da Cunha | Coimbra | § 29 |
| 32 | **24-III-1623** | W 686 | 1636 | António de Gouveia | Lisboa | § 32 |
| 33 | **3-IV-1629** | Sacramento (W 762) | 1633 | Francisco Pereira | Lisboa | § 37 |
| 34 | **3-IV-1629** | W 748 | 1637 | Inácio da Costa | Lisboa | § 36 |
| 35 | **3-IV-1629** | Sacramento (W 773) | 1640 | José Estêvão de Almeida | Lisboa | § 40 |
| 36 | **3-IV-1629** | Sacramento (W 755) | 1660 | Michel Trigault | Coimbra | § 35 |
| 37 | **18-IV-1630** | W 792 | 1636 | Bartolomeu de Roboredo | Lisboa | § 39 |
| 38 | **21-III-1634** | W 818 | 1636 | Gabriel de Magalhães | Coimbra | § 38 |
| 39 | **26-III-1640** | Nossa Senhora da Atalaia (W 877) | 1646 | Matias da Maia | Coimbra | § 41 |
| 40 | **30-III-1643** | W 914 | 1651 | Feliciano Pacheco | Coimbra | § 44 |
| 41 | **30-III-1643** | W 915 | 1651 | Manuel Jorge | Coimbra | § 46 |
| 42 | **30-III-1643** | W 917 | — | Miguel Barbosa | Lisboa | § 43 |
| 43 | **6-IV-1645** | W 927 | 1672 | Pedro Zuzarte | Coimbra | § 42 |
| 44 | **20-IV-1650** | W 963 | — | Manuel Carvalho | Lisboa | § 49 |
| 45 | **23-III-1655** | S. Francisco (W 994) | 1664 | Baltasar Diego da Rocha | Évora | § 52 |
| 46 | **23-III-1655** | Capitaina (W 988) | 29-VI-1657 | Gonçalo de Oliveira | Coimbra | § 45 |
| 47 | **16-IV-1655** | W 1083 | 1669 | Francisco da Veiga | Lisboa | § 53 |
| 48 | **4-IV-1657** | Bom Jesus da Vidigueira (W 1040) | 1659 | André Ferrão | Coimbra | § 47 |
| 49 | **4-IV-1657** | S. Lourenço das Almas (W 1020) | 1659 | José de Magalhães | Coimbra | § 51 |
| 50 | **19-IV-1658** | W 1049 | 1667 | Manuel de Pereira | Coimbra | § 55 |
| 51 | **6-IV-1661** | W 1059 | 1664 | Diogo de Sotomaior | Lisboa | § 54 |
| 52 | **6-IV-1661** | W 1057 | 1665 | Francisco Pimentel | Lisboa | § 50 |
| 53 | **15-IV-1666** | W 1093 | 1671 | Nicolau da Fonseca | Lisboa | § 60 |
| 54 | **15-IV-1666** | W 1091 | I-1673 | Tomé (Sancho) Pereira | Coimbra | § 58 |
| 55 | **27-IV-1667** | W 1099 | 1691 | Manuel Rodrigues | Évora | § 56 |
| 56 | **22-IV-1668** | W 1107 | 1690 | Francisco Simões | Lisboa | § 61 |
| 57 | **1-III-1672** | W 1118 | 1675 | Aleixo Coelho | Évora | § 48 |
| 58 | **15-III-1673** | W 1150 | 1674 | Simão Rodrigues | Coimbra | § 57 |
| 59 | **19-IV-1677** | S. Pedro (W 1178) | II-1680 | José Monteiro | Coimbra | § 59 |
| 60 | **19-IV-1677** | S. Pedro (W 1167) | 1693 | Pedro da Costa | Évora | § 63 |
| 61 | **4-IV-1680** | Sto. António (W 1197) | 1680 | José Soares | Coimbra | § 65 |
| 62 | **4-IV-1680** | Sto. António (W 1194) | 2-X-1684 | Manuel Mendes | Coimbra | § 66 |
| 63 | **26-III-1681** | W 1204 | 1691 | Francisco Pinto | Coimbra | § 67 |
| 64 | **1682** | — | 18-VII-1694 | João de Sá | Lisboa | § 85 |
| 65 | **29-III-1682** | Santiago (W 1221) | 1696 | António Simões | Coimbra | § 70 |
| 66 | **29-III-1682** | Santiago (W 1214) | VIII-1684 | Joachim Calmes | Coimbra | § 69 |
| 67 | **29-III-1682** | Santiago (W 1213) | 1685 | Miguel do Amaral | Coimbra | § 68 |
| 68 | **1684** | W 1235 | 1668 | Diogo Vidal | Lisboa | § 71 |
| 69 | **1685** | W 1240 | 1692 | Manuel Osório | Coimbra | § 72 |
| 70 | **8-IV-1690** | W 1278 | 1700 | José de Almeida | Lisboa | § 64 |
| 71 | **8-IV-1690** | W 1281 | — | Leonardo Teixeira | Coimbra | § 83 |
| 72 | **1692** | W 1321 | 21-VII-1694 | Cristoforo Fiori | Lisboa | § 91 |
| 73 | **1694** | W 1333 | 4-V-1696 | António da Silva | Coimbra | § 62 |
| 74 | **1694** | W 1336 | 1694 | Inácio Lopes | Coimbra | § 76 |
| 75 | **1694** | W 1338 | X-1699 | Antão Dantas | Coimbra | § 93 |
| 76 | **1694** | W 1335 | X-1697 | António de Barros | Coimbra | § 78 |
| 77 | **1694** | W 1332 | 1700 | Domingos Magalhães | Lisboa | § 84 |
| 78 | **1694** | W 1331 | 1699 | João Baptista | Coimbra | § 80 |
| 79 | **1694** | W 1330 | X-1697 | Manuel da Mata | Coimbra | § 81 |
| 80 | **1695** | W 1351 | 17-XI-1704 | António Ferreira | Lisboa | § 94 |
| 81 | **1695** | W 1346 | 1696 | António Lopes, júnior | Coimbra | § 82 |
| 82 | **1695** | W 1345 | X-1697 | António da Costa | Lisboa | § 79 |
| 83 | **1695** | W 1342 | 13-XI-1696 | Carlos de Resende | Lisboa | § 73 |
| 84 | **1695** | W 1344 | 13-X-1696 | Luís de França | Lisboa | § 75 |
| 85 | **1695** | W 1353 | 1697 | Manuel Ribeiro, sénior | Coimbra | § 96 |
| 86 | **1695** | W 1354 | 1695 | Matias Rodrigues | Coimbra | § 97 |
| 87 | **1695** | W 1350 | 17-IV-1698 | José Pereira | Lisboa | § 86 |
| 88 | **1695** | W 1343 | 1696 | João Pereira | Évora | § 74 |
| 89 | **1696** | W 1363 | 1705 | António de Magalhães | Coimbra | § 90 |
| 90 | **1696** | W 1361 | 1704 | João Duarte | Lisboa | § 87 |
| 91 | **1699** | W 1398 | 1701 | Domingos de Brito | Évora | § 88 |
| 92 | **1699** | W 1403 | 1700 | João Mourão | Lisboa | § 100 |
| 93 | **1699** | W 1399 | 1704 | Manuel Teles | Lisboa | § 95 |
| 94 | **1701** | W 1450 | 10-XI-1703 | Manuel de Sousa | Lisboa | § 99 |
| 95 | — | — | **1702** | Francisco da Silva | Coimbra | § 77 |
| 96 | — | — | **1704** | Marcos Silveiro | Lisboa | § 89 |
| 97 | **1706** | W 1492 | — | Miguel Vieira | Lisboa | § 102 |
| 98 | — | — | **VI-1707** | José Simões | Coimbra | § 98 |
| 99 | **1708** | W 1511 | X-1710 | João Francisco Cardoso | Lisboa | § 92 |
| 100 | **12-IV-1714** | W 1585 | 1717 | Francisco da Costa | Évora | § 107 |
| 101 | **12-IV-1714** | W 1581 | 1720 | Luís de Caldas | Coimbra | § 105 |
| 102 | **1-IV-1715** | S. Francisco Xavier (W 1589) | 1724 | António de Melo | Coimbra | § 101 |
| 103 | **14-III-1716** | Sta. Ana (W 1601) | 31-VIII-1716 | Caetano Lopes | Coimbra | § 108 |
| 104 | **14-III-1716** | Sta. Ana (W 1598) | 3-VIII-1716 | Francisco Cordes | Lisboa | § 103 |
| 105 | **14-III-1716** | Sta. Ana (W 1600) | 31-VIII-1716 | Manuel Pinto | Coimbra | § 106 |
| 106 | **17-IV-1717** | W 1621 | 27-V-1718 | Francisco Alberto | Coimbra | § 111 |
| 107 | **1725** | W 1690 | 26-VIII-1726 | Luís de Sequeira | Lisboa | § 109 |
| 108 | **1725** | W 1691 | 1726 | Martim Correa | Lisboa | § 115 |
| 109 | **1725** | W 1689 | 1725 | Policarpo de Sousa | Coimbra | § 114 |
| 110 | **1725** | W 1688 | 26-VIII-1726 | Domingos Pinheiro | Lisboa | § 104 |
| 111 | **1725** | W 1687 | 26-VIII-1726 | Paulo de Mesquita | Lisboa | § 110 |
| 112 | — | — | **1726** | José de Sousa | Coimbra | § 113 |
| 113 | **1727** | W 1709 | 1742 | António Gomes | Coimbra | § 119 |
| 114 | **4-IV-1730** | W 1752 | 1732 | Agostinho de Barros | Coimbra | § 112 |
| 115 | **4-IV-1730** | W 1753 | 1734 | João de Barros | Lisboa | § 117 |
| 116 | **4-IV-1730** | W 1736 | 1743 | Manuel de Aguiar | Évora | § 116 |
| 117 | **25-IV-1732** | W 1800 | 5-VII-1762 | Manuel de Carvalho | Coimbra | § 118 |
| 118 | **13-IV-1735** | W 1824 | 1737 | Félix da Rocha | Lisboa | § 120 |
| 119 | **13-IV-1735** | W 1828 | 1738 | João de Loureiro | Lisboa | § 122 |
| 120 | **1744** | W 1907 | — | Bartolomeu de Azevedo | Lisboa | § 123 |
| 121 | **1745** | W 1908 | 1745 | Dionísio Ferreira | Lisboa | § 126 |
| 122 | **1746** | W 1911 | 1752 | Manuel Viegas | Évora | § 121 |
| 123 | **1746** | W 1913 | 1751 | António Pires | Lisboa | § 124 |
| 124 | **1748** | W 1941 | 1754 | Manuel da Motta | Coimbra | § 125 |
| 125 | **1749** | W 1942 | 1751 | José de Espinha | Lisboa (Arroios) | § 127 |
| 126 | **1750** | W 1989 | 1755 | Inácio Pires | Coimbra | § 128 |
| 127 | — | W 1956 | **22-VIII-1751** | Manuel de Matos | Évora | § 131 |
| 128 | **1754** | W 2071 | 13-V-1759 | André Rodrigues | Lisboa | § 129 |
| 129 | — | W 2099 | **1759** | José Bernardo de Almeida | Lisboa | § 130 |
| 130 | — | — | — | Diego Gonçales | Évora | § 20 |
| 131 | — | — | — | Domingos Pereira | Évora | § 27 |

---

## 6. Lista cronológica — biografias

### 1 · 1542 / 1548 — Pedro de Alcáçova †
**`deh-pedro-de-alcacova`** · E. Coimbra **1542** (reentrou em Goa, 2-V-1548) · n. c. 1523 · † 1579 (Goa?)

Nascido c. 1523, entrou em Coimbra em 1542, saiu, e **reentrou na Companhia em Goa a
2 de Maio de 1548**. Acompanhou S. Francisco Xavier de Goa a Malaca e em 1552 foi ao
Japão (Kagoshima, 14 de Agosto de 1552). Em 1553 voltou do Japão à ilha de **Sanciam
(Chang-tch'ouan, Shangchuan)**, de que tomou o nome, e seguiu para Goa em 1555. Não era
sacerdote, segundo Sommervogel (VIII, col. 1600), contra M 443, 669. Morreu em **1579**
— e não c. 1553, como se repetiu (AHU ms 1659, f. 17; HS 42, 27; Goa 24, 87v; DI XI,
652). A sua presença chinesa reduz-se a Sanciam em 1553, onde tomou o nome.

**Fontes.** DEHERGNE, *Répertoire*, n.º 15, p. 44 — [doc 65, p. 44](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p44). Cotes: DI III, [822](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1553-1557/p908); DI XI, [652](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1577-1580/p738); Pf. [5](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p44), [8](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p47); Schütte, 874; Streit IV, 1399.

### 2 · 1543 — Belchior Nunes Barreto
**`deh-belchior-nunes-barreto`** · E. Coimbra **11-III-1543** (Mestre em Artes) · n. Porto 1519/20 · † Goa 10-VIII-1571

Natural do Porto (1519 ou 1520), mestre em Artes, entrou em Coimbra a 11 de Março de 1543.
Embarcou para a Índia a 10 de Março de 1551 na *Esfera* (W 31) e em 1553 era
vice-provincial das Índias Orientais, com o Japão incluído. Em 1555-56 estava em
Sanciam e Lampacao e foi **três vezes a Cantão** resgatar portugueses cativos — para
Streit (IV, 737) e D'Elia (I, 139) o **primeiro jesuíta efectivamente entrado no
continente chinês**; fundou a missão do Kwangtung. Partiu para o Japão em Junho de
1556 (com Gaspar Vilela), foi vice-provincial de Cochim (1565) e visitador da Índia
(1566). Morreu em Goa a 10 de Agosto de 1571. Era irmão de D. João Nunes Barreto,
patriarca da Etiópia.

**Fontes.** DEHERGNE, *Répertoire*, n.º 589, p. 225 — [doc 65, p. 225](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p225). Cotes da notícia: DI III, 81, 579; IV, 909; V, 799; W 31; Pf. 8; Franco, *Imagem… Coimbra* I, 361-391; Schütte, *MHJ* I, 1257.

### 3 · 1543 — Belchior Miguel Carneiro Leitão
**`deh-belchior-miguel-carneiro-leitao`** · E. Coimbra **25-IV-1543** · n. Coimbra c. 1519 · † Macau 19-VIII-1583

Natural de Coimbra (c. 1519), entrou a 25 de Abril de 1543. Embarcou a 1 de Abril de
1555 no *S. Filipe* (W 47) já como **bispo de Niceia** e coadjutor com futura sucessão
do patriarca da Etiópia, D. João Nunes Barreto; chegou a Goa em Setembro. Nomeado por
Pio V **bispo do Japão e da China** (1566), chegou a Macau em Junho de 1568; esteve em
Cantão em 1569 (?) e em 1575. A 23 de Janeiro de 1576 foi criado o **bispado de Macau**
— mas o primeiro titular efectivo, Leonardo de Sá, só chegaria em 1581 — e em 1582
resignou. Fundou em 1569 a **Santa Casa da Misericórdia e o hospital de Macau**. Morreu
em Macau a 19 de Agosto de 1583 (HS 42, 27v diz 29 de Agosto, por erro). Dehergne
assinala a notícia com «Rever!».

**Fontes.** DEHERGNE, *Répertoire*, n.º 143, p. 83 — [doc 65, p. 83](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p83). Cotes: DI III, [829](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1553-1557/p915); DI IV, [882](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1557-1560/p951); W [47](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p25); Pf. [12](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p51); Schütte; Manuel Teixeira, *Macau e a sua Diocese* II, 73-83; AHU ms 1659, f. 1-3.

### 4 · 1544 — Francisco Pérez
**`deh-francisco-perez`** · E. Coimbra **25-I-1544** · n. Villanueva de Barcarrota (Badajoz) c. 1514 · † Negapatam 1583

Espanhol, natural de Villanueva de Barcarrota (diocese de Badajoz), c. 1514; já
sacerdote, entrou em Coimbra a 25 de Janeiro de 1544. Embarcou no *Flor de la Mar* a
8 de Abril de 1546 (W 9); fundou a residência de Malaca (1548) e em 1552 era superior
nas Índias. Partiu para Cantão em Abril de 1562 e a 29 de Agosto de 1563 estava *in
Sinis* (= Macau), com a embaixada do vice-rei de Goa; a 21 de Novembro de 1565 estava
em Cantão. **Fundou a residência jesuíta de Macau** com o P. Manuel Teixeira e o
escolar André Pinto (1564 a Dezembro de 1565), de que foi o primeiro superior. Chamado
a Goa pelo visitador Álvares em 1568, morreu em Negapatam a 12/22 de Fevereiro de 1583.

**Fontes.** DEHERGNE, *Répertoire*, n.º 628, p. 239 — [doc 65, p. 239](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p239). Cotes: DI IV, [911](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1557-1560/p980); DI VI, [841](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1563-1566/p915); DI VII, [745](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1566-1569/p825); W [9](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p23); Pf. [9](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p48); Schütte, 797; Wicki, AHSI 34 (1965), 36-78.

### 5 · 1546 — Baltasar Gago
**`deh-baltasar-gago`** · E. Lisboa **1546** · n. Lisboa 1515 · † Goa 9-I-1583

Nascido em **Lisboa** em **1515**, entrou na Companhia aí em **1546**. Embarcou a **17 de Março de 1548** no *S. Pedro* (W 19), destinado à China, mas seguiu para o **Japão**, onde esteve de **7 de Setembro de 1552** a **1560**, prisioneiro em **Hakata**. Passou ao **Hainan** de **Novembro de 1560** a **Maio de 1561** e a **Macau** de **1561** a **1 de Janeiro de 1562**, ganhando depois **Malaca** e **Goa**, e em **1571** a ilha de **Chorão**. Morreu em **Goa** a **9 de Janeiro de 1583**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 345, p. 142 — [doc 65, p. 142](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p142). Cotes: DI V, [269](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1561-1563/p353); DI IV, [780](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1557-1560/p849); DI VIII, [416](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1569-1573/p513); DI X, [36](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1575-1577/p106); DI XII, [897](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1580-1583/p966); W [19](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p23); Goa 24 I, 120; Pf. [9](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p48)

### 6 · 1550 — Antonio Díaz
**`deh-antonio-diaz`** · E. Portugal **1550** · n. 1524 (naturalidade desconhecida) · † Chaul 1581

Espanhol e «novo cristão», nascido em **1524**, sem naturalidade conhecida; entrou na Companhia em **Portugal** em **1550**. Acompanhou em **1552** o P. Morais ao **Ceilão** e em **1554** o P. Nunes Barreto à **China**, e em **Agosto de 1555** estava na ilha de **Sanciam (Shangchuan)**. Em **1558** estava em **Goa**; em **1566** era subdiácono e só muito mais tarde sacerdote, missionário dos Paravas na **Índia**. Morreu em **Chaul** em **1581**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 251, p. 114 — [doc 65, p. 114](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p114). Cotes: DI VII, [76](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1566-1569/p156); DI X, [934](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1575-1577/p1004); DI XII, [606](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1580-1583/p675); Goa 31, 420v.

### 7 · 1550 — Cristóvão da Costa
**`deh-cristovao-da-costa`** · E. Coimbra **3-I-1550** · n. 1529 (ou 1525) · † Macau 1582

Nascido em 1529 (ou 1525), entrou em Coimbra a 3 de Janeiro de 1550. Embarcou a 10 de
Março de 1551 (W 37); esteve em **Malaca de 1561 a 1572** e em 1575 em **Macau**, onde
foi **superior em 1576**. Foi duas vezes a **Cantão** em 1575 — dois meses na primeira,
um mês na segunda (D'Elia I, 140). Sacerdote em Goa, professou os três votos antes de
1558. Morreu em Macau em 1582 (Streit IV, 869 diz 1581 ou 1583, por erro).

**Fontes.** DEHERGNE, *Répertoire*, n.º 209, p. 102 — [doc 65, p. 102](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p102). Cotes: DI X, [505](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1575-1577/p575), [698](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1575-1577/p768); DI XII, [6](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1580-1583/p75); W [37](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p24); JS 7 II, 291; HS 42, 27.

### 8 · 1551 — Manuel Teixeira
**`deh-manuel-teixeira`** · E. Lisboa **1-II-1551** · n. Miranda do Douro, diocese de Bragança 1536 · † Goa 19-III-1590

Natural de **Miranda do Douro** (diocese de Bragança), **1536**; entrou em **Lisboa** a **1 de Fevereiro de 1551** e embarcou **não sacerdote** a **10 de Março de 1551** na *Esfera* (W 34), chegando a **Goa** em **Setembro de 1551**, onde encontrou Francisco Xavier em **Fevereiro-Abril de 1552** e fez os primeiros votos em **1553**. Partiu de **Goa** a **27 de Abril de 1563** com o P. Francisco Pérez e o embaixador português na China, via **Malaca**, onde se lhes juntou o escolar André Pinto, e chegou a **Macau** a **29 de Julho de 1563**. No fim de **Janeiro de 1564** foi com Baltasar da Costa à **ilha do Pinhal (Lantao)**; esteve nas feiras de **Cantão** de **18 de Novembro a 1 de Dezembro de 1564** e de **21 de Novembro ao início de Dezembro de 1565**, e em **1565** fundou com o P. Francisco Pérez a **residência jesuíta de Macau** (futuro colégio de S. Paulo, 1594) e a igreja da Mãe de Deus. Voltou a **Goa** em **1568**, foi **reitor de Cochim** (1569-1572) e **vice-provincial das Índias** (1573-1574); sacerdote em **1560** e professo em **Goa** a **30 de Novembro de 1568**, morreu em **Goa** a **19 de Março de 1590**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 837, p. 306 — [doc 65, p. 306](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p306). Cotes: DI IV, [704](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1557-1560/p773), [920](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1557-1560/p989); DI V, [811](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1561-1563/p895); DI VI, [9](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1563-1566/p83), [850](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1563-1566/p924); DI VII, [209](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1566-1569/p289), [613](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1566-1569/p693); DI VIII, [829](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1569-1573/p926); DI IX, [294](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1573-1575/p364); DI X, [32](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1575-1577/p102), [1116](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1575-1577/p1186); DI XII, [1036](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1580-1583/p1105); W [34](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p24); Lus. 1, 30; Goa 24, 40v, 85; Goa 47, 338; Pf. [9](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p48)

### 9 · 1557 — Amador da Costa †
**`deh-amador-da-costa`** · E. Coimbra **5-VIII-1557** · n. Faial (Açores) 1536 · † Macau 1577

Natural da ilha do Faial (Açores), n. 1536; entrou em Coimbra a 5 de Agosto de 1557 e
em 1569 retomou os estudos escolásticos, destinando-se ao sacerdócio. Embarcou **não
sacerdote** a 7 de Março de 1576 no *Santa Catarina* (W 181). Escreveu «da China» a
23 de Novembro de 1577 (texto publicado em DI X, 1042), descrevendo a viagem até
Malaca e terminando com a chegada do recado do visitador Valignano para partir para a
China, **a caminho do Japão**. Morreu «en Chine» em 1577 — em Macau (DI XI, 550).

**Fontes.** DEHERGNE, *Répertoire*, n.º 203, p. 100 — [doc 65, p. 100](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p100). Cotes: DI X, [1042](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1575-1577/p1112); DI XI, [550](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1577-1580/p636); W [181](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p29); Streit IV, n.º 971; HS 42, 27.

### 10 · 1562 — Duarte de Sande
**`deh-duarte-de-sande`** · E. Lisboa **VI-1562** · n. Guimarães 1547 · † Macau VII-1599

Natural de **Guimarães**, perto de Braga, em **1547** (e não **1531**), antes de **25 de Outubro**; entrou em **Lisboa** em **Junho de 1562**, com quinze anos e meio. Embarcou a **24 de Março de 1578** no *S. Luís* como superior dos jesuítas destinados às Índias (W 196) e foi **reitor em Baçaim**. Deixou **Goa** a **1 de Maio de 1585** e chegou a **Macau** a **31 de Julho** de **1585**, sendo **superior da missão da China de 1585 a 1597**; esteve em **Tchao-k'ing fou** de **Agosto de 1585** a **Novembro de 1587**, em **Chao-tcheou** de **Julho a Setembro de 1591** e de novo em Macau em **1592** e a **4 de Novembro de 1596**. Professou em **Goa** a **15 de Janeiro de 1584** e morreu em **Macau** no fim de **Julho de 1599**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 741, p. 277 — [doc 65, p. 277](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p277). Cotes: Lus. 43, 181; W [196](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p30); Goa 24, 161, 180; JS 26, 1; JS 13 I, 24; Lus. 2, 15a; JS 14, 19; HS 43, 53v; DI XI, [21](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1577-1580/p107); DI XII, [1033](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1580-1583/p1102); Pf. [44](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p83)

### 11 · 1566 — Diogo Pinto
**`deh-diogo-pinto`** · E. Lisboa **1566** · n. Quintela, diocese de Miranda c. 1544-1548 · † Macau (colégio) 20-IX-1618

Natural de **Quintela** (diocese de Miranda), entre **1544** e **1548**; entrou em **Lisboa** em **1566**. Embarcou a **7 de Março de 1576** no *Santa Catarina* (W 179) para **Malaca** e daí para **Ternate** e **Amboina**; estava em **Macau** a **24 de Janeiro de 1611** e em **Cantão** a **4 de Maio de 1596**. Morreu no colégio de **Macau** a **20 de Setembro de 1618**. A notícia de Dehergne está truncada — repete o início —, pelo que só estes dados se apuram.

**Fontes.** DEHERGNE, *Répertoire*, n.º 641, p. 242 — [doc 65, p. 242](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p242). Cotes: W [179](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p29); DI XII, [143](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1580-1583/p212)

### 12 · 1568 — Rui Barreto
**`deh-rui-barreto`** · E. Coimbra **28-XII-1568** (ou 1572) · n. Mora (Évora) 1552 · † Fukien 1611

Natural de Mora (diocese de Évora), 1552; entrou em Coimbra a 28 de Dezembro de 1568
(ou 1572). Embarcou já sacerdote no *Chagas* a 4 de Abril de 1579 (W 206). Foi
**procurador nas Índias** (1587), esteve no **Japão** em 1594, em **Nagasaki** em 1597
e em **Macau** em 1610. Morreu em **1611, a caminho do Japão**: o navio naufragou no
**Fukien** e foi morto por piratas (DI XI, 24). Dehergne remete para a notícia de
António de Abreu (n.º 1).

**Fontes.** DEHERGNE, *Répertoire*, n.º 79, p. 63 — [doc 65, p. 63](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p63). Cotes: DI XI, [24](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1577-1580/p110); W [206](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p30); Pf. [125](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p164); Schütte, 882; JS 25, 32v.

### 13 · 1576 — António de Almeida
**`deh-antonio-de-almeida`** · E. Coimbra **4-I-1576** · n. Trancoso (Viseu) 1557 · † Shiuchow 17-X-1591

Natural de Trancoso (diocese de Viseu), 1557; entrou em Coimbra a 4 de Janeiro de 1576.
Embarcou **não sacerdote** a 10 de Abril de 1584 no *Relíquias* (W 254) e chegou a
**Macau** a 31 de Julho de 1585. Partiu para **Cantão** a 8 de Outubro de 1585; de 23
de Janeiro a Julho de 1586 esteve em «Ciquione» (**Shaoshing**, Tchö-kiang); de Agosto
de 1588 a Agosto de 1589 em «Sciaochino» (**Shiuhing**, Tchao-k'ing, Kwangtung); em
1589 na residência de «Sciaoceo» (**Shiuchow**, Chao-tcheou). Doente, voltou a Macau
(fim de 1590 a Setembro de 1591) e regressou a Shiuchow, onde **morreu a 17 de Outubro
de 1591**. Sacerdote a 25 de Março de 1585 em Goa.

**Fontes.** DEHERGNE, *Répertoire*, n.º 19, p. 46 — [doc 65, p. 46](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p46). Cotes: DI; W [254](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p32); Pf. [42](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p81); Schütte, 874; AnG 602; Franco, *Imagem… Coimbra* II, 611.

### 14 · 1576 — Manuel Dias, o Velho
**`deh-manuel-dias-o-velho`** · E. Évora **30-XII-1576** · n. Alpalhão, diocese de Portalegre 1559 · † Macau 28-XI-1639

Natural de **Alpalhão** (diocese de Portalegre), **1559**; entrou em **Évora** a **30 de Dezembro de 1576**. Embarcou a **13 de Abril de 1585** no *Santiago* (W 260) e naufragou na **costa de Sofala**, passando por **Goa**; chegou a **Macau** a **20 de Julho de 1597**, onde foi nomeado **reitor** a **4 de Agosto**, e a **Pequim** a **9 de Agosto de 1602**, onde se demorou dois meses. Foi **superior da missão da China do Sul** de **1603 a 1609**, com residência em **Nanchang** (**Março de 1604**), onde sofreu perseguição de **Agosto de 1607** a **21 de Outubro de 1608**; de novo **reitor de Macau** de **1 de Dezembro de 1611** ao fim de **Abril de 1615**, e **visitador** em **1622** e de **6 de Abril de 1635** a **15 de Outubro de 1639**, revendo as missões da China, Japão, Tonquim e Sião. Professou em **Goa** a **9 de Julho de 1595** e morreu em **Macau** a **28 de Novembro de 1639**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 255, p. 115 — [doc 65, p. 115](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p115). Cotes: JS 134, 303; Lus. 43 II, 514v; W [260](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p32); JS 18, 107; Lus. 2, 100; Pf. [74](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p113)

### 15 · 1583 — João da Rocha
**`deh-joao-da-rocha`** · E. Coimbra **1583** · n. Santiago de Priscos (Braga) 1565 · † Hangchow 23-III-1623

Natural de Santiago de Priscos (diocese de Braga), 1565; entrou em 1583 — **em Coimbra**,
segundo a Carta Anua de 1623. Embarcou para a Índia a 11 de Abril de 1586 (W 290) e chegou
a Macau em Agosto de 1591. Em Julho de 1597 estava em **Chao-tcheou**; a 23 de Junho de
1598 em **Nan-tch'ang fou**; no fim de 1600 em **Nanquim**, onde baptizou K'iu T'ai-Sou e
Siu Kouang-K'i (1603). De 1609 a 1616 em Nan-tch'ang, **traduziu o catecismo português
para chinês** («cartilha»); em 1616 em **Kien-tch'ang** (Kiangsi), depois Changchow
(Fukien), Kiating e Hangchow. Em Junho de 1622 era **superior da missão da China**.
Sacerdote c. 1592, professou em Nanquim a 26-27 de Abril de 1604. Morreu em Hangchow a
23 de Março de 1623.

**Fontes.** DEHERGNE, *Répertoire*, n.º 694, p. 261 — [doc 65, p. 261](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p261). Cotes: W [290](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p33); Lus. 3, 122; D'Elia I, 383; Pf. [67](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p106); JS 43, 63.

### 16 · 1584 — João Soeiro
**`deh-joao-soeiro`** · E. Coimbra **1584** · n. Montemor-o-Velho (Coimbra) 1566 · † Macau VIII-1607

Natural de Montemor-o-Velho (diocese de Coimbra), 1566; entrou em Coimbra em 1584.
Embarcou **não sacerdote** a 11 de Abril de 1586 (W 287) e chegou a Macau em Julho/Agosto
de 1591. Esteve em **Nanchang (Nan-tch'ang fou)** a 24 de Dezembro de 1595 e ainda em
1604; em Macau em Maio de 1607. Sacerdote em Macau c. 1595, professou em 1604. Morreu em
**Macau em Agosto de 1607** (D'Elia III, 264; RBS 269), ainda que outras fontes o façam
morrer em Kweilin fou, em Nanchang, ou a 16 de Agosto de 1605 em Macau. O seu *Tratado
para instrução dos catecúmenos* está na BN (Courant 6834-6844 e 9201(6); chin. 9254 é o
*Tratado do Decálogo*).

**Fontes.** DEHERGNE, *Répertoire*, n.º 801, p. 295 — [doc 65, p. 295](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p295). Cotes: W [287](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p33); JS 25, 82; D'Elia I, 373; III, 264; Pf. [56](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p95); Streit V, 975.

### 17 · 1584 — André Palmeiro
**`deh-andre-palmeiro`** · E. Coimbra **14-I-1584** (com 15 anos) · n. Lisboa 1569 · † Macau 4-IV-1635

Natural de Lisboa, 1569; entrou em Coimbra a 14 de Janeiro de 1584, «com 15 anos».
Embarcou na *Nossa Senhora da Guia* a 21 de Abril de 1617 para as Índias (W 625).
**Visitador** das províncias do Malabar (1618-1621) e de Malabar e Goa (1621-1626), esteve
na Costa da Pescaria em 1620 (os jesuítas dela ausentes desde 1609, aí voltaram em Março
de 1621). Visitador do **Japão e da China** desde 21 de Dezembro de 1624 — de facto de
1626 a 1635: chegou a **Macau a 18 de Julho de 1626** e **presidiu à conferência de
Kiating em 1627**, onde se mostrou adversário do emprego de «Tien» e «Chang-ti» para
designar Deus. Em 1628 estava em **Pequim** e em 1631 na **Cochinchina**. Professou em
Coimbra a 27 de Julho de 1603. Morreu em Macau a 4 de Abril de 1635.

**Fontes.** DEHERGNE, *Répertoire*, n.º 606, p. 231 — [doc 65, p. 231](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p231). Cotes: W [625](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p43); JS 25, 293; JA 49-V-2 f. 220; 49-V-8 f. 507-535; Pf. [195](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p234); Schütte, 986; Margiotti, 57.

### 18 · 1588 — Pedro Ribeiro
**`deh-pedro-ribeiro`** · E. Coimbra **1588** · n. Portalegre 1570 · † Hangchow 1640

Natural de Portalegre, 1570; entrou em 1588 (Lus. 44, 69) — **não** «Petrogam, 1572,
E. 1590» de JS 134, 303. Embarcou **não sacerdote** no *S. João* a 4 de Abril de 1600
(W 420) e chegou a Macau em 1604; a 11 de Abril de 1604 estava em **Nanquim**; em 1613
em **Nanchang (Nan-tch'ang fou)**; em 1615 em Macau; em 1628 em **Shanghai**, depois no
**Kiang-nan e Tchö-kiang**. Sacerdote c. 1604, professou em Namyung («In Nan hium
civitate provinciae Cantonensis») a 24 de Fevereiro de 1617. Morreu em **Hangchow em
1640**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 682, p. 256 — [doc 65, p. 256](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p256). Cotes: W [420](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p37); Lus. 44, 69; 4, 18; D'Elia II, 277; Pf. [81](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p120)

### 19 · 1589 — Gaspar Ferreira
**`deh-gaspar-ferreira`** · E. Coimbra **III-1589** · n. Fornos de Algodres (Viseu) 1571 · † Cantão 27-XII-1649

Natural de Castrofornos — hoje **Fornos de Algodres** (diocese de Viseu), 1571; entrou em
Coimbra em Março de 1589 (Lus. 44, 25). Embarcou **não sacerdote** a 4 de Abril de 1593
no *S. Bartolomeu* (W 339) e ficou em Macau. **Saiu de Macau em Fevereiro de 1604** e,
por Meiling e Nanquim, chegou a **Pequim em Agosto de 1604**. Em **Paoting fou** (1607)
e **mestre dos noviços em Nanchang** (1607); em 1612 em **Shiuchow** (Chao-tcheou),
transferido a 27 de Abril de 1607 para Namyung (Nan-hiong); escreve do **Tchö-kiang** a
2 de Outubro de 1617; em **Kienchang do Kiangsi** (1630), no **Honan**, e em **Cantão**
(1648). Sacerdote c. 1607, professou em Namyung a 21 de Novembro de 1612. Morreu em
**Cantão a 27 de Dezembro de 1649**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 303, p. 129 — [doc 65, p. 129](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p129). Cotes: W [339](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p34); JS 134, 303; 25, 65v; Lus. 3, 265; D'Elia II, 279; Pf. [78](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p117); Streit V, n.º 2065.

### 20 · 1590 — Diego Gonçales †
**`deh-diego-goncales`** · E. Évora **22-IV-1590** · n. Tavira 1568 · † Fukien (rio de «Tchin-tcheou») 1611

Natural de **Tavira**, no Algarve, **1568**; entrou em **Évora** a **22 de Abril de 1590**. Morreu em **1611**, no **rio de «Tchin-tcheou», no Fukien**, a caminho do **Japão** (Pf. 125). Schütte chama-lhe **Domingos Gonçalvez**; Dehergne regista ainda um **Diogo Gonçalves**, português, embarcado não sacerdote a **4 de Abril de 1591** (W 316), mas não o identifica com este.

**Fontes.** DEHERGNE, *Répertoire*, n.º 378, p. 153 — [doc 65, p. 153](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p153). Cotes: Lus. 44 I, 234; Pf. [125](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p164); W [316](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p34).

### 21 · 1592 — Jerónimo Rodrigues, júnior
**`deh-jeronimo-rodrigues-junior`** · E. Évora **1592** · n. Montemor-o-Novo, diocese de Évora c. 1575 · † ? 13-IX-1631

Natural de **Montemor-o-Novo** (diocese de Évora), c. **1575**; entrou em **Évora** em **1592**. Embarcou **não sacerdote** a **10 de Abril de 1596** (W 354) e chegou a **Macau** a **20 de Julho de 1597**; em **Janeiro de 1605** estava em **Chao-tcheou** e depois em **Nan-tch'ang fou**, de onde partiu a **15 de Maio de 1609** para **Macau**, onde chegou a **21 de Outubro**. Foi **visitador em 1619-1621**. Sacerdote em **1604**, professou «in urbe Machaensi» a **31 de Julho de 1616**; morreu a **13 de Setembro de 1631** (ou a **10 de Agosto**, segundo outros), e Dehergne assinala quatro jesuítas homónimos contemporâneos no Extremo Oriente.

**Fontes.** DEHERGNE, *Répertoire*, n.º 704, p. 264 — [doc 65, p. 264](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p264). Cotes: Lus. 44, 73v; W 354; JS 25, 80v; Lus. 4, 33; Pf. [82](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p121)

### 22 · 1593 — Pedro Marques, sénior
**`deh-pedro-marques-senior`** · E. Évora **I-1593** · n. Mourão, diocese de Évora 1577 · † 12-VI-1657 (circunstâncias incertas)

Natural de **Mourão** (diocese de Évora), **1577**; entrou em **Évora** em **Janeiro de 1593**. Embarcou a **4 de Abril de 1600** no *S. João* (W 419) e passou por **Goa** (1600), **Macau** (1603, 1617, 1635), **Japão** (1609-1614), **Cambodja** (1616), **Cochinchina** (1619), **Tonquim** (1627), **Hainan** (1633) e **Manila** (1640). Professou os quatro votos em **1616** e era sacerdote desde c. **1606**; em **1643** era **provincial do Japão**. Morreu a **12 de Junho de 1657**, «em circunstâncias incertas»; Dehergne distingue-o do Pedro Marques natural de **Estremoz** (**1585**, E. **1600**).

**Fontes.** DEHERGNE, *Répertoire*, n.º 517, p. 203 — [doc 65, p. 203](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p203). Cotes: JS 25, 81, 115v; Pf. [216](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p255); JS 35, 228-253.

### 23 · 1593 — Manuel Dias, o Novo
**`deh-manuel-dias-o-novo`** · E. Coimbra **2-II-1593** · n. Castelo Branco 1574 · † Hangchow 4-III-1659

Natural de Castelo Branco (diocese da Guarda), 1574; entrou em Coimbra a 2 de Fevereiro
de 1593. Embarcou a 11 de Abril de 1601 no galeão *Santiago* (W 426); esteve em Goa
(c. 1601) e **seis anos em Macau**; em **Shiuchow** (Chao-tcheou) em 1611 e em **Pequim
em 1613, como astrónomo**. **Visitador das missões** em 1614-1615; em 1616, na perseguição
de Nanquim, exilado em Macau; em 1621 em Pequim. **Vice-provincial da China (1623-1635)**:
em 1627 em Shanghai e depois Hangchow, em 1634 em Nanchang fou (Kiangsi), em 1638 em
Foochow fou (Fukien), em 1639 em Ningpo (exilado), em 1648 em Yenping fou (Fukien); de
novo vice-provincial em 1650-1654. **Traduziu para chinês literário os evangelhos dos
domingos e festas.** Professou «in urbe Maccaensi» a 18 de Setembro de 1616. Morreu em
**Hangchow a 4 de Março de 1659** (a anual de 1660 diz 1 de Março).

**Fontes.** DEHERGNE, *Répertoire*, n.º 254, p. 114 — [doc 65, p. 114](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p114). Cotes: W [426](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p37); JS 134, 336; Lus. 4, 44; Pf. [106](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p145); Streit V, 965-968; Needham IV-3, 578, 586.

### 24 · 1593 — Feliciano da Silva
**`deh-feliciano-da-silva`** · E. Coimbra **15-XII-1593** · n. Oliveira de Frades (Viseu) 1579 · † Nanquim 9-V-1614

Natural de Oliveira de Frades (diocese de Viseu), 1579; entrou em Coimbra a 15 de
Dezembro de 1593 (Lus. 44, 140v). Embarcou **não sacerdote** no galeão *Santiago* a
11 de Abril de 1601 (W 427) e chegou a **Macau em 1604**; em **Nanquim** em Fevereiro
de 1605; de novo em Macau em 1608; em **1610 volta à missão**: **Pequim** a 3 de Maio de
1611, **Shanghai** em Setembro de 1612, **Hangchow** de 1612 a 1614. Doente, foi levado
a Nanquim, onde **morreu a 9 de Maio de 1614**. Dehergne corrige Pfister (305), que
atribuía o n.º 110 a um «Feliciano da Silva, Lin Ma-no Neng-Ting» — é erro, como o
próprio Pfister nota.

> **Atenção ao número.** No exemplar impresso a notícia vem numerada **712**, fora da
> sequência (771 → 712 → 713); a transcrição usa o número lógico **772**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 772, p. 287 — [doc 65, p. 287](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p287). Cotes: W [427](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p37); Lus. 44, 140v; Pf. [83](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p122); AnG 263; HS 43, 57.

### 25 · 1601 — Simão Antunes †
**`deh-simao-antunes`** · E. Coimbra **1601** · † rio «Tchin-tcheou», Fukien 1611

Embarcou **sendo noviço** na *Nossa Senhora da Bigonha* a 25 de Março de 1602 (W 477).
Morreu no **rio de «Tchin-tcheou», no Fukien, em 1611**, a caminho do Japão (HS 43a, 50v
diz 1612). Não se conhece naturalidade. Dehergne distingue-o do irmão coadjutor Simão
Antunez (n. 1546, E. 1567, m. 1580 em Goa). A entrada em Coimbra — **Casa de Provação de
Coimbra, 1601** — foi estabelecida no projecto *Portugal no entry* (confiança alta).

**Fontes.** DEHERGNE, *Répertoire*, n.º 44, p. 53 — [doc 65, p. 53](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p53). Cotes: W [477](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p38); Pf. [125](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p164); HS 43a, 50v; DI VIII, [425](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1569-1573/p522)

### 26 · 1602 — Álvaro Semedo
**`deh-alvaro-semedo`** · E. Évora **30-IV-1602** · n. Nisa, diocese de Portalegre 1586 · † Cantão 18-VII-1658

Natural de **Nisa** (diocese de Portalegre), **1586**; entrou em **Évora** a **30 de Abril de 1602**. Chegou a **Nanquim** em **1613** e esteve em **Macau** (1616), no **Kiang-si** e no **Kiang-nan** (1621), no **Tchö-kiang**, em **Sian (Si-ngan fou)** (1625) e em **Nanchang fou** (1629); foi **procurador da vice-província em Roma** (1636) e **vice-provincial da China** em **1645-1650** e de novo em **1654-1657**. Em **1648** estava no **colégio de Macau** «quasi procurator vice-provinciae», em **1649** em **Cantão** — onde se demorou alguns meses depois da tomada da cidade pelos tártaros, em **Dezembro de 1650** — e em **1657** em **Hangchow**. Sacerdote antes de **1608**, professou a **10 de Junho de 1624** (documento perdido); morreu em **Cantão** a **18 de Julho de 1658** (HS 48, 9 diz **10 de Agosto**).

**Fontes.** DEHERGNE, *Répertoire*, n.º 756, p. 283 — [doc 65, p. 283](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p283). Cotes: JS 80, 38v; JS 134, 336; JA 49-IV-66 f. 83; JA 49-V-14 f. 166v; HS 48, 9; Pf. [143](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p182); RBS 226, 338.

### 27 · 1602 — Domingos Pereira †
**`deh-domingos-pereira`** · E. Évora **12-XI-1602** · n. Alveito, diocese de Évora 1587 ou 1612 · † China (rio Coam) 3-XII-1667

Irmão coadjutor português, natural de **Alveito** (diocese de Évora). O registo dá a entrada em **Évora** a **12 de Novembro de 1602**, mas a notícia conhece **dois** irmãos coadjutores deste nome — um nascido em **1587** e outro em **1612**, entrados na Companhia em **1603** e **1631** — e não decide qual deles é o missionário da China; o mais velho embarcou a **20 de Março de 1611** (W 585). Morreu na **China**, «in flumine Coam» (talvez o **Yang-tseu-kiang**), a **3 de Dezembro de 1667**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 616, p. 236 — [doc 65, p. 236](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p236). Cotes: HS 48, 33v; Lus. 44 I, [200](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1604-T4-LUS-44-I-199.html); W [585](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p42); Lus. 44 II, [501](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1633-T1-LUS-44II-481.html); W [340](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p34).

### 28 · 1604 — Estêvão Coelho †
**`deh-estevao-coelho`** · E. Évora **1604** · n. Abrantes, diocese da Guarda 1586 · † Malabar 1622

Natural de **Abrantes** (diocese da Guarda), **1586**; entrou em **Évora** em **1604**. Embarcou **não sacerdote** a **23 de Março de 1609** no *Nossa Senhora de Jesus* (W 564), destinado à **China** segundo Franco, e chegou c. **1610**; em **1616** preparava-se para ganhar **Malaca**. Sacerdote c. **1617** (em Malaca?), morreu no **Malabar** em **1622**. Dehergne pergunta se terá ido além de **Macau**; resta dele uma *Relaçâo das couzas da China*, manuscrita.

**Fontes.** DEHERGNE, *Répertoire*, n.º 185, p. 96 — [doc 65, p. 96](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p96). Cotes: Lus. 44, 229v; W [564](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p41); JS 26, 20; Pf. [982](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p448)

### 29 · 1606 — Simão da Cunha
**`deh-simao-da-cunha`** · E. Coimbra **13-I-1606** (Mestre em Artes) · n. Coimbra 1589 · † Macau 4-IX-1660

Natural de Coimbra, 1589; entrou a 13 de Janeiro de 1606, sendo Mestre em Artes. Embarcou
para as Índias a 16 de Abril de 1618 (W 647) e chegou a **Hangchow em 1624**; em 1629 no
**Fukien**. Em 1648 era **superior das residências de Kienning fou** e, durante **dez
anos, procurador da vice-província chinesa**. Em 1657 em **Yenping (Yen-p'ing), Fukien**;
**vice-provincial da China em 1657-1659**; a partir de 16 de Janeiro de 1659 **visitador
da China e do Japão**. Em 1659, a 22 de Abril, em Macau, e depois em **Pequim**; em 1660
atribui o **Kwangtung e o Kwangsi à província do Japão**. Professou a 2 de Dezembro de
1626 (fórmula não encontrada). Morreu em **Macau a 4 de Setembro de 1660**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 232, p. 107 — [doc 65, p. 107](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p107). Cotes: W [647](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p44); JS 134, 311v, 336; JS 25, 169, 179v, 293; JA 49-V-14 f. 152; Pf. [198](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p237); AHU ms 1659, f. 108.

### 30 · 1608 — João Fróis
**`deh-joao-frois`** · E. Évora **1608** · n. Portalegre 1591 · † Hangchow 11-VII-1638

Natural de **Portalegre**, **1591** (e não **1581**, como queria Streit); entrou em **Évora** em **1608**. Embarcou no *S. Carlos* em meados de **Abril de 1618** (W 648) e passou a **Goa** e depois à **China**; escreveu a anual de **Macau** a **4 de Novembro de 1622** e em **1624** era **reitor do seminário de Hangchow**, no **Tchö-kiang**, missionando no **Kiangnan**. A **4 de Janeiro de 1640** Roma nomeou-o **vice-provincial da China do Norte**, mas já tinha morrido. Professou em «Xam hai» (**Shanghai**) a **23 de Abril de 1628**, assinando «Froes»; morreu em **Hangchow** a **11 de Julho de 1638** (HS 43, 64v diz **2 de Julho**).

**Fontes.** DEHERGNE, *Répertoire*, n.º 340, p. 140 — [doc 65, p. 140](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p140). Cotes: Lus. 44 I, [281](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1611-T1-LUS-44-I-273.html); W [648](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p44); Lus. 5, 15; HS 43, 64v; Pf. [186](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p225)

### 31 · 1608 — Rui de Figueiredo
**`deh-rui-de-figueiredo`** · E. Évora **17-II-1608** · n. Coruche, diocese de Évora 1594 · † K'ai-fong fou 9-X-1642

Natural de **Coruche** (diocese de Évora), **1594**; entrou em **Évora** a **17 de Fevereiro de 1608**. Embarcou em meados de **Abril de 1618** no *S. Amaro*, com o irmão Manuel de Figueiredo (W 637, 645); estava em **Macau** a **22 de Junho de 1622** e depois em **Hangchow**, **Ningpo** (**1627**) e **Kaifeng do Honan** (c. **1631**), missionando também no **Hukwang**. Sacerdote em **Goa** c. **1620**, professou em «Hâm-cheû» (**Hangchow**) a **17 de Abril de 1628**. Morreu em **K'ai-fong fou** a **9 de Outubro de 1642**, durante o cerco da cidade; Dehergne distingue-o de Rui Mendes de Figueiredo, da província do Japão.

**Fontes.** DEHERGNE, *Répertoire*, n.º 314, p. 132 — [doc 65, p. 132](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p132). Cotes: JS 134, 304; Lus. 44 I, [281](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1611-T1-LUS-44-I-273.html); W [637](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p43), 645; Lus. 5, 14; HS 47, 62; Pf. [158](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p197)

### 32 · 1608 — António de Gouveia
**`deh-antonio-de-gouvea`** · E. Lisboa **2-V-1608** · n. Gouveia 1592 · † Foochow, Fukien 14-II-1677

Natural de **Gouveia** em **1592** — a notícia começa por «Casai, d. de Vizeu», e Lus. 44 II, 313 diz «Gouvea, d. de Coïmbre, 1594» —, entrou em **Lisboa** a **2 de Maio de 1608**; a data é incerta, pois Dehergne hesita entre 1608 (Rivière 4634), 1609 (JS 25, 184) e 1611, por ter sido «dimissus, iterum admissus» (W, p. 370). Embarcou **para a Índia** a **24 de Março de 1623** (W 686), estava em **Goa** em **1624** e na **China** em **1636**; passou por **Hangchow** e **Wuchang (Wou-tch'ang fou)** e em **1648** fixou-se em **Foochow (Fou-tcheou fou), capital do Fukien**, onde em **1656** contava oito cristandades. Preso na perseguição de **1665** e relegado para **Cantão**, foi aplicado à província do Japão em **1666**, **vice-provincial da China de 1669 a 1672** e visitador durante oito meses; professou em **Fukien** a **14 de Julho de 1646**. Morreu em **Foochow** a **14 de Fevereiro de 1677**, com 27 anos de missão, deixando obra de historiador e o *Innocentia Victrix* (**1671**).

**Fontes.** DEHERGNE, *Répertoire*, n.º 381, p. 153 — [doc 65, p. 153](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p153). Cotes: Lus. 44 II, [313](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1614-T1-LUS-44II-302.html); Lus. 39, [133v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1623-T4-LUS-39-c130.html); Lus. 6, 142-142v; JS 25, 183, 184; JS 107, 129; JS 134, 312v, 348; W [686](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p45); HS 49, 5v; Pf. [220](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p259); JA 49-IV-15 f. 362; JA 49-V-16, 467-504.

### 33 · 1610 — Francisco Furtado
**`deh-francisco-furtado`** · E. Coimbra **1610** · n. Faial (Açores) 1589 · † Macau 21-XI-1653

Natural da ilha do Faial (Açores), 1589; entrou em 1610 (Lus. 44 II, 311v). Embarcou em
meados de Abril de 1618 no *S. Carlos* (W 646) e chegou a **Macau a 15 de Julho de 1619**.
Esteve em **Kiating (Kiangnan)**, depois **Hangchow (1625)**; em 1630 no **Shensi** e
c. 1631 na residência de **Sian (Si-ngan fou)**. **Vice-provincial da China (1635-1641)**:
nessa qualidade abandona em 1640 à província do Japão a **Coreia** (ainda não evangelizada).
De 1641 a 1650, em **Pequim**, superior das seis residências do Norte. **Vice-provincial
da China do Sul e visitador** a partir de 8 de Setembro de 1646 (e de 2 de Dezembro de
1647), de facto de 1650 até à morte; em 1646-47 em **Puchow (Shansi)**. Sacerdote c. 1616,
professou em Hangchow a 3 de Maio de 1626. Morreu em **Macau a 21 de Novembro de 1653**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 342, p. 141 — [doc 65, p. 141](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p141). Cotes: W [646](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p43); JS 134, 300, 303v; Lus. 44 II, [311v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1614-T1-LUS-44II-302.html); 4, 263; Pf. [151](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p190); Streit V, n.º 2148.

### 34 · 1611 — António Francisco Cardim
**`deh-antonio-francisco-cardim`** · E. Évora **24-II-1611** · n. Viana do Alentejo, diocese de Évora 1596 · † Macau 30-IV-1659

Filho de **Jorge Cardim Fróis**, desembargador da Casa da Suplicação, e de **Catarina de Andrade** — tiveram dez filhos, nove dos quais entraram em religião —, entrou na Companhia em **Évora** a **24 de Fevereiro de 1611**. Esteve em **Goa** de **Abril de 1618** a **29 de Maio de 1623**, data em que passou a **Macau**; trabalhou no **Kwangtung de 1623 a 1625**, seguiu para o **Sião (1626-1629)**, **Manila** (**13 de Dezembro de 1629**), a **Cochinchina** (**1630**) e a corte de **Quecho, no Tonquim** (**15 de Março de 1631**). Foi **reitor do Colégio de Macau de 31 de Agosto de 1632 a 23 de Maio de 1636** e **procurador no processo dos mártires do Japão** até **11 de Setembro de 1638**, quando passou a **procurador**; em **Roma** em **1647**, regressou por **Lisboa** (**15 de Abril de 1649**), demorou-se em **Moçambique** entre **1649 e 1650** e chegou a **Goa em Maio de 1650**, registando-se uma estadia **perto de Malaca** a **15 de Junho de 1652**. Professou em **Macau** a **15 de Agosto de 1630**, escrevia ainda de **Macau** a **6 de Fevereiro de 1654** e morreu aí a **30 de Abril de 1659**; a bibliografia da notícia detém-se no seu **mapa**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 138, p. 82 — [doc 65, p. 82](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p82). Cotes: Pf. [183](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p222)

### 35 · 1618 — Michel Trigault
**`deh-michel-trigault`** · E. Coimbra **9-I-1618** · n. Douai 1602 · † Cantão 30-IX-1667

Flamengo, natural de Douai («Belga, patria Duaco»), 1602; **entrou no Portugal a 9 de
Janeiro de 1618** (Lus. 44 II, 363) — o noviciado foi o de Coimbra. Embarcou a 3 de Abril
de 1629 no *Sacramento* (W 755) e chegou em 1630. A 3 de Outubro de 1630 partiu para
**Sian (Si-ngan fou, Chen-si)** e depois, «sine socio», para **Kiangchow (Chan-si)**
(1648); em 1660 em Kiangchow e em **T'ai-yuan fou**. **Preso em Kiangchow com Herdricht**,
conduzido a Pequim e **exilado a 7 de Março de 1665**; a 1 de Outubro de 1667 em **Cantão**.
Sacerdote antes de 1627; professou a 9 de Outubro de 1640 em Kiangchow. Morreu em **Cantão
a 30 de Setembro de 1667**. Era sobrinho do P. Nicolas Trigault.

**Fontes.** DEHERGNE, *Répertoire*, n.º 849, p. 311 — [doc 65, p. 311](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p311). Cotes: W [755](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p47); Lus. 44 II, [363](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1619-T1-LUS-44II-349.html), [438](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1627-T10-LUS-44II-438.html); 6, 6; JS 134, 312, 336v, 352; Pf. [211](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p250); BNB XXV-2 (1932), 639-641.

### 36 · 1621 — Inácio da Costa
**`deh-inacio-da-costa`** · E. Lisboa **1621** (a notícia diz 1617) · n. Ilha do Faial, Açores 1603 · † Cantão 11-V-1666

Natural da **ilha do Faial (Açores)**, **1603** — e não 1590 —, entrou em **Lisboa** em **1621**, ainda que a notícia dê a entrada como **1617**; embarcou a **3 de Abril de 1629** (W 748), com o alias **Nunes**. Em **1634** estava em **Foochow**, em **1637** em **Puchow, Shansi**, em **1638** no **Shensi** e em **1640** e **1648** em **Sian (Si-ngan) fou**, onde professou a **4 de Novembro de 1640**. **Vice-provincial da China de 1658 a 1661**, estava em **1663** em **Yenping, Fukien**; preso a **13 de Setembro de 1665**, foi exilado para **Cantão**, onde chegou a **21 de Março de 1666** (JS 134, f. 353, 355 diz 25 de Março). Morreu em **Cantão** a **11 de Maio de 1666** — HS 48, 84 traz por erro 11 de Maio de 1664.

**Fontes.** DEHERGNE, *Répertoire*, n.º 212, p. 103 — [doc 65, p. 103](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p103). Cotes: W [748](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p47); JS 134, 312, 336v, 352, 353, 355; Lus. 6, 7; HS 48, 84, 86; Pf. [218](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p257)

### 37 · 1622 — Francisco Pereira
**`deh-francisco-pereira`** · E. Lisboa **1622** · n. Lisboa 1607 · † Macau 1634

Natural de **Lisboa**, **1607**, e conhecido em chinês por **Li Fan-tsi** e **Jen-Fang**, entrou em **Lisboa** em **1622** e embarcou **não sacerdote** no *Sacramento* a **3 de Abril de 1629** (W 762). Chegou ao **Honan** em **1633** e em **1634** estava em **Foochow, Fukien**; foi sacerdote por volta de **1633**. Morreu em **Macau** em **1634** (JS 117, 74), e não nas Índias. Dehergne assinala que há um irmão coadjutor do mesmo nome, nascido no **Porto** em **1605** e entrado em **1627** (Lus. 44 II, 506v).

**Fontes.** DEHERGNE, *Répertoire*, n.º 619, p. 236 — [doc 65, p. 236](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p236). Cotes: W [762](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p47); JS 134, 312v; JS 117, 74; Lus. 44 II, [506v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1633-T1-LUS-44II-481.html); Pf. [220](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p259)

### 38 · 1625 — Gabriel de Magalhães
**`deh-gabriel-de-magalhaes`** · E. Coimbra **1625** · n. Pedrógão Grande (Coimbra) 1610 · † Pequim 6-V-1677

Natural de Pedrógão («ex oppido Pedrogam prioratus Crati»), perto de Coimbra, 1610, da
família do navegador Magalhães; entrou em 1625 (Lus. 44 II, 457), tendo estudado na
Universidade de Coimbra. Embarcou **não sacerdote** a 21 de Março de 1634 (W 818); em
**Goa** (1634) e em **Hangchow** (1640). Em **Chengtu (Tch'eng-tou), Sseu-tch'ouan, de
28 de Agosto de 1642 a 1647**, com as dificuldades da tirania de Tchang hien-tchong.
Em **Pequim de 1648 a 1677**: com Buglio **funda a igreja do Tong-t'ang em 1655**; foi
**engenheiro e construtor de autómatos**, duas vezes preso, torturado e condenado à morte
(lápide nos Arch. d. Jap. jes., leg. 22). Sacerdote c. 1634, professou a 5 de Fevereiro
de 1660. Morreu em **Pequim a 6 de Maio de 1677**; K'ang-hi ofereceu-lhe a lápide.

**Fontes.** DEHERGNE, *Répertoire*, n.º 506, p. 199 — [doc 65, p. 199](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p199). Cotes: W [818](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p48); JS 134, 320 sq., 326; JS 124, 107, 147; JS 126, 129-152; Pf. [251](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p290); Buglio, *Abrégé* (1688), 371-385.

### 39 · 1625 — Bartolomeu de Roboredo
**`deh-bartolomeu-de-roboredo`** · E. Lisboa **1625** · n. Alpalhão, diocese de Portalegre 1607 · † Cantão 4-X-1647

Natural de **Alpalhão**, **1607** (a notícia escreve «Alpalham»), entrou em **Lisboa** em **1625** (Lus. 44 II, 453v) e embarcou **não sacerdote** a **18 de Abril de 1630** (W 792). Em **1635** estava nas **Índias**, em **1636** em **Macau** e em **1638** em **Manila**, como **procurador das missões da China**; a **4 de Novembro de 1639** escrevia de **Macau** ao geral Mutius Vitelleschi (JS 18 I, 183) e a **27 de Dezembro** fazia a anual do colégio de Macau (JS 18 I, 195-208). Morreu em **Cantão** a **4 de Outubro de 1647**. Dehergne duvida da identificação: pergunta se será o mesmo que Streit (VII, 2185) chama P. Bartolomeo Roueredo — autor sobre a China sem nunca lá ter sido missionário — e se será espanhol, notando que não figura nos catálogos das Filipinas, do Japão, da China nem de Goa.

**Fontes.** DEHERGNE, *Répertoire*, n.º 688, p. 259 — [doc 65, p. 259](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p259). Cotes: Lus. 44 II, [453v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1628-T1-LUS-44II-441.html); W [792](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p48); JS 18 I, 183, 195-208.

### 40 · 1628 — José Estêvão de Almeida
**`deh-jose-estevao-de-almeida`** · E. Lisboa **1628** · n. Esgueira, diocese de Coimbra 1612 · † 1647

Natural de **Esgueira** (diocese de Coimbra), **1612**, entrou em **Lisboa** em **1628** e embarcou **sendo noviço** no *Sacramento* a **3 de Abril de 1629** (W 773). Em **1640 ou 1641** estava em **Sian (Si-ngan fou), Shensi**, em **1645** em **Puchow, Shansi** e depois em **Pequim**. Morreu em **1647** (HS 47, 68v), sem lugar indicado. Pfister diz **1644**, massacrado **perto de Nanchang (Nan-tch'ang fou)** durante a guerra civil (Pf. 248) — hipótese que a notícia regista sem a adoptar.

**Fontes.** DEHERGNE, *Répertoire*, n.º 24, p. 47 — [doc 65, p. 47](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p47). Cotes: W [773](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p47); JS 134, 320; HS 47, 68v; Pf. [248](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p287)

### 41 · 1629 — Matias da Maia
**`deh-matias-da-maia`** · E. Coimbra **10-V-1629** · n. Atalaia (Lisboa) 1616 · † costa da Cochinchina 15-I-1667

Natural da Atalaia (diocese de Lisboa), 1616; entrou a 10 de Maio de 1629, com 14 anos.
Embarcou a 26 de Março de 1640 na *Nossa Senhora da Atalaia* (W 877) e foi **prisioneiro
dos holandeses**; escreve de **Macau em 1646**. Em 1651 **vice-reitor de Macau**; em 1653
em **Hainan**, de que assina a anual a 8 de Novembro de 1656. **Provincial do Japão
(1658-1661)**, depois **vice-provincial da China (1663-1666)**; em 1665 em **Kanchow
(Kan-tcheou) do Kiangsi**; em 1666 em Macau, onde escreve a anual do Japão e da China
(1 de Janeiro de 1666); de novo reitor de Macau. Professou em Goa a 25 de Março de 1650.
Morreu no **naufrágio na costa da Cochinchina, a 15 de Janeiro de 1667** (HS 48, 104v diz
19 de Janeiro).

**Fontes.** DEHERGNE, *Répertoire*, n.º 509, p. 200 — [doc 65, p. 200](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p200). Cotes: W [877](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p50); JS 48, 9-15, 48-81, 103; JS 25, 152; Lus. 7, 1; Pf. [284](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p323); Schütte, *MHJ* I, 1234.

### 42 · 1635 — Pedro Zuzarte †
**`deh-pedro-zuzarte`** · E. Coimbra **1635** · n. Loures (Lisboa) 1616 · † Lisboa 28-II-1688

Natural de Loures (diocese de Lisboa), 1616; entrou em 1635 (Lus. 44 II, 619: «Jusarte»).
Mestre em Artes, **reitor do colégio de Santa Fé**, **visitador da missão do Mogor** e
**reitor do colégio de Agra**. **Reitor do colégio de Macau em 1666**; estando em
**Cantão**, foi eleito **procurador da província do Japão** (catal. de 1673, em Zi-ka-wei);
nessa qualidade encontra-se em **Como (Itália), em Agosto de 1672**, onde recebe os últimos
votos do P. Alessandro Cicero, futuro bispo na China. Professou em Goa a 8 de Setembro de
1652. Morreu em **Lisboa a 28 de Fevereiro de 1688**. A sua presença chinesa documenta-se
por Macau (reitoria) e por Cantão (1672) — daí a marca †.

**Fontes.** DEHERGNE, *Répertoire*, n.º 918, p. 341 — [doc 65, p. 341](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p341). Cotes: W [927](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p52); Lus. 44 II, [619](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1642-T1S-LUS-44II-604.html); 7, 68; Goa 25, 171v; JS 25, 183; Ital. 16, 51; HS 49, 216.

### 43 · 1635 — Miguel Barbosa †
**`deh-miguel-barbosa`** · E. Lisboa **1635** · n. Braga 1620 · † Golfo de Hainan 1653

Irmão coadjutor natural de **Braga**, **1620**, entrou em **Lisboa** em **1635** (Lus. 44 II, 616) e embarcou a **30 de Março de 1643** (W 917). Morreu no **golfo de Hainan** em **1653**, provavelmente num naufrágio. Pfister (Pf. 264) diz que serviu na corte de Constantino, filho de Yong-li, «c'est une légende» (TP 1934, 109 n. 1); HS 48 ignora a sua morte.

**Fontes.** DEHERGNE, *Répertoire*, n.º 73, p. 62 — [doc 65, p. 62](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p62). Cotes: Lus. 44 II, [616](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1642-T1S-LUS-44II-604.html); W [917](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p51); HS 48; Pf. [264](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p303)

### 44 · 1636 — Feliciano Pacheco
**`deh-feliciano-pacheco`** · E. Coimbra **1636** · n. Braga 1622 · † Hwaian V-VI-1687

Natural de Braga, 1622; entrou em 1636 (Lus. 44 II, 612v). Embarcou **não sacerdote** a
30 de Março de 1643 (W 914); nas Índias em 1644 e, em 1647, no **colégio de S. Paulo o
Novo, Goa**. Em **Shanghai (Kiangnan), 1651**; em **Hwaian (Houai-ngan fou), 1660**; em
**1665 exilado em Cantão**, onde participa na **conferência de todos os missionários
relêguados (18 de Dezembro de 1667-26 de Janeiro de 1668)** sobre os ritos e o clero
indígena. **Vice-provincial da China em 1666-1669 e 1672-Dezembro de 1673**, em Nanquim;
**visitador** a partir de 15 de Abril de 1670, de facto de 1674 a 1677, em **Nanquim**
(onde converteu o vice-rei). Em 1683 em **Hwaian**. Sacerdote antes de 1647, professou em
Hangchow a 20 de Maio de 1657. Morreu em **Hwaian em Maio ou Junho de 1687**. Em Hwaian,
em 1660, **descobre os «ciganos» chineses** («Suen min ti: saber contar e divinar»).

**Fontes.** DEHERGNE, *Répertoire*, n.º 601, p. 229 — [doc 65, p. 229](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p229). Cotes: W [914](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p51); Goa 25, 98; JA 49-V-14 f. 709v; JS 25, 293; 117, 210; Lus. 7, 228; Pf. [277](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p316)

### 45 · 1637 — Gonçalo de Oliveira †
**`deh-goncalo-de-oliveira`** · E. Coimbra **1637** · n. 1619 (?) · † Nanquim 26-VII-1657

Segundo Pfister, n. 1619 e entrou em 1637. Embarcou no *Capitaina* a 23 de Março de 1655
(W 988) e **chegou a Nanquim a 29 de Junho de 1657**; **morreu em Nanquim a 26 de Julho
de 1657**, conforme a anual de 1657 de Gabriel de Magalhães (HS 48, 54 faz dele um
«Gonsalvus di Oliveira» morto a 29 de Setembro de 1658 na China). Dehergne pergunta se
será o mesmo que um «Gondiçalus de Oliveira», n. Ouvém (Lisboa) 1623 e E. 1638 (Lus. 44
II, 646). A notícia é, pois, uma identificação em aberto; a presença chinesa reduz-se a
poucas semanas em Nanquim.

**Fontes.** DEHERGNE, *Répertoire*, n.º 595, p. 227 — [doc 65, p. 227](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p227). Cotes: W [988](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p54); JA 49-V-14 f. 150v; HS 48, 54; Lus. 44 II, [646](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1645-T1-LUS-44II-630.html); Pf. [305](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p344)

### 46 · 1638 — Manuel Jorge
**`deh-manuel-jorge`** · E. Coimbra **1638** · n. Coimbra 1621 · † Nanquim 28-IX-1677

Natural de Coimbra, 1621; entrou em 1638 (Lus. 39, 75v). Embarcou **não sacerdote** «para
as Índias» a 30 de Março de 1643 (W 915) e chegou a **Macau em 1651**. Em Maio de 1655 em
**Hangchow**, onde escreve a anual de 1652-1654; no **Kiangnan** e em **Shanghai**; em 1658
em **Nanquim**, onde **constrói a igreja** (1660); em **Hwaian (Houai-ngan), 1662**; exilado
em **Cantão** (1665); de volta a Hwaian em 1671 e depois a Nanquim. Sacerdote nas Índias
antes de 1651; professou «Nam Kim, Sinarum regno» a 12 de Novembro de 1658 (Lus. 7, 234),
entre as mãos do P. Simão da Cunha, e — por dúvida sobre a forma — repetiu a profissão em
Pequim, entre as mãos do P. Jacques le Faure (Lus. 8, 139). Morreu em **Nanquim a 28 de
Setembro de 1677**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 420, p. 170 — [doc 65, p. 170](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p170). Cotes: W [915](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p51); Lus. 39, [75v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1610-T10-LUS-39-75.html); 7, 234; 8, 139; Pf. [276](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p315)

### 47 · 1640 — André Ferrão
**`deh-andre-ferrao`** · E. Coimbra **1640** · n. Ceia (Coimbra) c. 1625 · † Foochow 1661

Natural de Ceia (diocese de Coimbra), c. 1625; entrou em 1640 (Lus. 44 II, 646). Embarcou
a 4 de Abril de 1657 (W 1040) e chegou a **Macau a 29 de Janeiro de 1659**, onde assina a
anual da vice-província da China de 1656. Ainda em 1659 em **Hwaian (Houaingan fou),
Kiang-sou**. Professou em Macau a 16 de Fevereiro de 1659 (assina «Ferram»). Morreu em
**Foochow (Fou-tcheou fou, Fukien) em 1661**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 296, p. 127 — [doc 65, p. 127](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p127). Cotes: W [1040](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p55); Lus. 44 II, [646](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1645-T1-LUS-44II-630.html); 7, 261; Pf. [315](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p354)

### 48 · 1643 — Aleixo Coelho
**`deh-aleixo-coelho`** · E. Évora **20-XI-1643** (a notícia diz 1645) · n. Viana do Alentejo, diocese de Évora 1626 · † Cambodja 3-II-1695

Natural de **Viana do Alentejo** (diocese de Évora), **1626**, entrou em **Évora** a **20 de Novembro de 1643** — a notícia dá **1645** (Lus. 44 II, 638v) — e embarcou a **1 de Março de 1672** (W 1118), chegando à **China** em **1675**. Esteve em **Cantão** e em **Março de 1691** passou ao **Sião** como **visitador do Sião, do Cambodja e da Cochinchina**. Professou no **Funchal, ilha da Madeira**, a **15 de Agosto de 1667**. Morreu depois de **1690**; seria o Aleixo Coelho morto no **Cambodja** a **3 de Fevereiro de 1695** (HS 49, 21v), e os catálogos dizem, em **1685**, que passou um ano em **Goa** e um ano na missão de **Cantão**, mas em **1682** que estivera um ano na missão de **Angola** e outro na de **Cantão** (JS 26, 39v; JS 25, 215).

**Fontes.** DEHERGNE, *Répertoire*, n.º 184, p. 95 — [doc 65, p. 95](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p95). Cotes: Lus. 44 II, [638v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1645-T1-LUS-44II-630.html); Lus. 8, 172; W [1118](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p58); JS 25, 215; JS 26, 39v; HS 49, 21v; Pf. [367](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p406)

### 49 · 1647 — Manuel Carvalho †
**`deh-manuel-de-carvalho-i`** · E. Lisboa **1647** · n. Lisboa 1629

Irmão coadjutor natural de **Lisboa**, **1629**, e conhecido em chinês por **Tchao Tchong Leang-Fou**, entrou em **Lisboa** em **1647** (JS 25, 172) e embarcou a **20 de Abril de 1650** (W 963). Segundo o catálogo do Japão de **1659**, esteve **dois anos na missão da China**; saiu da Companhia antes de **1665** (JS 25, 179v). Dehergne não lhe conhece a morte.

**Fontes.** DEHERGNE, *Répertoire*, n.º 148, p. 84 — [doc 65, p. 84](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p84). Cotes: W [963](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p53); JS 25, 172, 179v; Pf. [989](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p455)

### 50 · 1648 — Francisco Pimentel
**`deh-francisco-pimentel`** · E. Lisboa **1-II-1648** · n. Arganil, diocese de Coimbra 1629 · † Tonquim 5-IX-1675

Natural de **Arganil** (diocese de Coimbra), **1629**, entrou em **Lisboa** a **1 de Fevereiro de 1648** e embarcou a **6 de Abril de 1661** (W 1057). Em **1665** estava no **colégio de Macau** e em **1668** em **Cantão**, com o embaixador português **Manuel de Saldanha**, de cuja jornada deixou a *Breve Retaçâo*; partiu no início de **Janeiro de 1670** e a **31 de Julho de 1670** teve lugar a audiência imperial em **Pequim**. A **21 de Setembro de 1673** deixou **Macau** para o **Tonquim**, onde morreu a **5 de Setembro de 1675** (HS 49, 73v). Sacerdote antes de **1661**; os últimos votos ainda não estavam feitos em **1675** (JS 25, 206).

**Fontes.** DEHERGNE, *Répertoire*, n.º 636, p. 241 — [doc 65, p. 241](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p241). Cotes: W [1057](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p56); Lus. 45, [20v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1649-T1-LUS-45-C8.html); JS 25, 206; JS 26, 32; HS 49, 73v; Pf. [376](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p415)

### 51 · 1649 — José de Magalhães
**`deh-jose-de-magalhaes`** · E. Coimbra **1649** · n. Amarante (Braga) 1636 · † Macau 3-V-1683

Natural de Amarante (diocese de Braga), 1636; entrou em 1649 (JS 25, 171). Embarcou a
4 de Abril de 1657 no *S. Lourenço das Almas* (W 1020) e chegou a **Macau em 1659**; em
**Cantão em 1664** e em Macau em 1665-66, **destinado ao Hainan** (1665); no **Sião em
1671-1673**. Professou em Macau a 15 de Agosto de 1674. Morreu em **Macau a 3 de Maio de
1683**. Dehergne distingue-o do P. José de Magalhães morto no reino do Grão-Mogol em 1705.

**Fontes.** DEHERGNE, *Répertoire*, n.º 507, p. 200 — [doc 65, p. 200](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p200). Cotes: W [1020](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p55); Lus. 45, [180](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1655-T1-LUS-45-177.html); 9, 78; JS 25, 171, 179; AHU ms 1659, f. 109; Pf. [368](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p407)

### 52 · 1649 — Baltasar Diego da Rocha
**`deh-baltasar-diego-da-rocha`** · E. Évora **16-II-1649** · n. Vimieiro, diocese de Évora 1632 · † Macau 30-III-1694

Natural do **Vimieiro do Alentejo** (diocese de Évora), **1632** — «Transtaganus» —, entrou em **Évora** a **16 de Fevereiro de 1649** (JS 25, 185) e embarcou a **23 de Março de 1655** no galeão *S. Francisco* (W 994). Passou **cinco anos em Goa**, chegou a **Cantão** em **1664**, esteve no **Sião** em **1665** e no **Tonquim** em **1669**. Em **1673** foi enviado a **Roma** como **procurador da missão do Japão** e, de regresso, embarcou em **1683** para **Macau** (W 1227a). Professou em **Macau** a **15 de Agosto de 1674** (Lus. 9, 110) — e não a 2 de Fevereiro, como diz JS 25, 222v —; morreu em **Macau** a **30 de Março de 1694**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 691, p. 260 — [doc 65, p. 260](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p260). Cotes: W [994](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p54), 1227a; JS 25, 185, 222v; JS 26, 32v; Lus. 9, 110; HS 49; Pf. [369](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p408)

### 53 · 1650 — Francisco da Veiga
**`deh-francisco-da-veiga`** · E. Lisboa **26-II-1650** · n. ilhas (Açores ou Madeira?) 1631 · † Macau 1-II-1703

Natural das **ilhas** — «ex Azulan», talvez **Açores** ou **Madeira** —, **1631**, entrou em **Lisboa** a **26 de Fevereiro de 1650** (Lus. 45, 315v). Foi **missionário no Maranhão, Brasil, durante sete anos**: embarcou em **Lisboa** a **16 de Abril de 1655** e chegou ao **Maranhão** a **16 de Maio**. Voltou a embarcar em **Lisboa** a **15 de Abril de 1666** (W 1083); estava em **Macau** em **1669**, na **China** em **1671** e no **Hainan** em **1673**, e o catálogo do Japão de **1697** dá-o com 24 anos de missionação em «Aynan» (Hainan) e como **provincial do Japão**, cargo que exerceu de facto de **1696 a 1699**. Professou em **Kiungchow** a **2 de Fevereiro de 1675** e morreu em **Macau** a **1 de Fevereiro de 1703** (HS 50, 64 diz 10 de Fevereiro).

**Fontes.** DEHERGNE, *Répertoire*, n.º 875, p. 324 — [doc 65, p. 324](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p324). Cotes: W [1083](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p57); Lus. 45, [315v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1665-T1-LUS-45-309.html); Lus. 9, 112; JS 19, 107v, 186v; JS 25, 204, 232; JS 26, 36; SF III, 411; HS 50, 64; Pf. [380](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p419)

### 54 · 1654 — Diogo de Sotomaior
**`deh-diogo-de-sotomaior`** · E. Lisboa **15-III-1654** (a notícia diz 1651) · n. Viana do Alentejo, diocese de Évora 1635 · † 15-II-1683 (ou 10-IV-1683)

Natural de **Viana do Alentejo** (diocese de Évora), **1635** — «Transtaganus Vianensis» —, entrou em **Lisboa** a **15 de Março de 1654**, ainda que a notícia dê **1651** (JS 25, 185v), e embarcou a **6 de Abril de 1661** (W 1059). Em **1664** estava em **Macau** e em **1665** em **Cantão**, onde foi **procurador da vice-província da China**; em **1673** tornou-se, em **Goa**, **procurador da província do Japão** (JS 25, 204, 206). Professou a **15 de Agosto de 1675** na **casa professa de Goa** (Lus. 9, 206). Morreu a **15 de Fevereiro de 1683** — ou a **10 de Abril**, pois HS 49, 56v dá as duas datas a duas linhas de distância.

**Fontes.** DEHERGNE, *Répertoire*, n.º 804, p. 296 — [doc 65, p. 296](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p296). Cotes: W [1059](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p56); JS 25, 185v, 204, 206; Lus. 9, 206; HS 49, 56v; Pf. [370](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p409)

### 55 · 1655 — Manuel de Pereira
**`deh-manuel-de-pereira-ii`** · E. Coimbra **1655** · n. Lugar da Cruz 1637 · † Shanghai 18-V-1681

Natural do Lugar da Cruz, 1637; entrou em 1655 (Lus. 45, 181). Embarcou a 19 de Abril de
1658 (W 1049). Em 1663 «pertence a China, está em Goa acabando a Teologia» (JS 134,
346-347); em **Macau em 1667**; em **Shanghai em 1671 e 1673** (JS 25, 204v) — foi
**procurador**, diz-se em 1680. Sacerdote c. 1663; **professou a 2 de Fevereiro de 1679**
em Shanghai, «Xam hai in urbe Sinensi, in Ecclesia Societatis» — a «lao tié-tsu daong» de
Shanghai (BUA 1949, p. 325). Morreu em **Shanghai a 18 de Maio de 1681** (HS 49, 64 diz
29 de Maio). Dehergne distingue-o de outro Manuel Pereira, morto no colégio de Macau em
1715, talvez o n. Coimbra 1629, E. 1645.

**Fontes.** DEHERGNE, *Répertoire*, n.º 625, p. 238 — [doc 65, p. 238](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p238). Cotes: W [1049](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p55); JS 134, 346-347, 352, 365; JS 25, 204v; Lus. 9, 272; ARSI FG 722 n.º 7; Pf. [378](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p417)

### 56 · 1658 — Manuel Rodrigues
**`deh-manuel-rodrigues-ii`** · E. Évora **23-II-1658** · n. Sousel, diocese de Évora 18-X-1638 · † Nanquim 9-IV-1698

Natural de **Sousel** (diocese de Évora), **18 de Outubro de 1638**, entrou em **Évora** a **23 de Fevereiro de 1658** e embarcou **para a Índia** a **27 de Abril de 1667** (W 1099). Os atributos situam-no em **Macau** a **17 de Janeiro de 1691** e em **Nanquim** nesse ano, no **Shantung** em **1694**, em **Pequim** e de novo em **Nanquim** em **1698**, além de uma estadia no **Mysore** sem data. Morreu em **Nanquim** a **9 de Abril de 1698**. Do texto da notícia resta a dúvida final de Dehergne: pergunta se não haverá confusão com o **vice-visitador de Goa de 1692**, feito **provincial de Goa a 9 de Outubro de 1693** (Goa 27, 105) — leitura que Pfister (Pf. 398) também segue.

**Fontes.** DEHERGNE, *Répertoire*, n.º 710, p. 266 — [doc 65, p. 266](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p266). Cotes: Goa 27, 105; Pf. [398](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p437)

### 57 · 1659 — Simão Rodrigues
**`deh-simao-rodrigues`** · E. Coimbra **15-X-1659** · n. Évora 28-X-1645 · † Soochow 14/15-IV-1704

Natural de Évora, 28 de Outubro de 1645; entrou a 15 de Outubro de 1659. Embarcou a 15 de
Março de 1673 **com Intorcetta** (W 1150) e chegou a **Shanghai em 1674**. Em **Foochow
(Fukien) em 1677**; em 1678 **faz vir jesuítas espanhóis das Filipinas**; em **1679
chamado como astrónomo a Pequim**; em 1682 no **Fukien**; depois no **Kiangnan**: em 1684
em «Cham xo» (**Tch'ang-chou do Sou-tcheou fou**), em 1685 em **Tsungming (Tch'ong-ming)**,
em 1690 de novo em Tch'ang-chou e em 1700 em **Sou-tcheou fou**. Sacerdote antes de 1673,
professou em «Nân cham» (Kiangsi) a 2 de Fevereiro de 1682. Morreu em **Soochow a 14-15 de
Abril de 1704** (não em Outubro de 1704).

**Fontes.** DEHERGNE, *Répertoire*, n.º 719, p. 268 — [doc 65, p. 268](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p268). Cotes: W [1150](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p59); JS 134, 388, 397; Lus. 45, [319](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1665-T1-LUS-45-309.html); 10, 120; SF VII, 1217; Pf. [386](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p425)

### 58 · 1661 — Tomé (Sancho) Pereira
**`deh-tome-pereira`** · E. Coimbra **25-IX-1661** (Mestre em Artes) · n. S. Martinho do Vale (Braga) 1-XI-1645 · † Pequim 24-XII-1708

Natural de S. Martinho do Vale (diocese de Braga), 1 de Novembro de 1645; entrou em
Coimbra a 25 de Setembro de 1661, Mestre em Artes. Embarcou **não sacerdote** a 15 de Abril
de 1666 (W 1091). Em **Pequim em 1672 e Janeiro de 1673, como músico**; em **1689 no
tratado de Nerchinsk com os moscovitas**, com António Thomas, regressando a Pequim a 18 de
Outubro de 1689; **presidente interino do Tribunal das Matemáticas (1688-1694)**;
**vice-visitador e vice-provincial da China (1691-1695)**; quando Grimaldi foi nomeado
bispo de Pequim, Tomé Pereira teria sido seu coadjutor; **reconstruiu o Nan-t'ang**;
mandarim (1708 ?). Sacerdote antes de 1673, professou em Pequim a 15 de Agosto de 1680,
entre as mãos de Verbiest. Morreu em **Pequim a 24 de Dezembro de 1708**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 627, p. 238 — [doc 65, p. 238](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p238). Cotes: W [1091](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p57); JS 134, 397, 405, 411; JS 199 I, 63; Lus. 10, 34, 37; Pf. [381](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p420); Sebes, *The Diary of Thomas Pereira* (1961).

### 59 · 1661 — José Monteiro
**`deh-jose-monteiro`** · E. Coimbra **17-XII-1661** · n. Lisboa 9-VIII-1646 · † Macau 31-XII-1720

Natural de Lisboa, 9 de Agosto de 1646; entrou em Coimbra a 17 de Dezembro de 1661.
Embarcou no *S. Pedro* a 19 de Abril de 1677 (W 1178) e estava na **China em Fevereiro de
1680** (votos em **Wuchang**, 15 de Agosto de 1680). Trabalhou no **Hou-kouang**, em
**Nanchang (Jiangxi) em 1683-1684** e em **Foochow (Fou-tcheou fou, Fukien) a 13 de
Setembro de 1692**; **vice-provincial da China (1698-1707)**; em **Cantão a 2 de Abril de
1707**; **vice-provincial do Japão (1714)** e **provincial do Japão (1720)**; partiu de
Macau a 12 de Setembro de 1717. Morreu em **Macau a 31 de Dezembro de 1720**. Deixou mais
de 50 cartas às *Lettres édifiantes*.

**Fontes.** DEHERGNE, *Répertoire*, n.º 563, p. 217 — [doc 65, p. 217](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p217). Cotes: W [1178](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p59); Lus. 10, 50, 51; JS 134, 437; JS 199 I, 65; Pf. [394](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p433)

### 60 · 1665 — Nicolau da Fonseca †
**`deh-nicolau-da-fonseca`** · E. Lisboa **1665** · n. Macau 1642 · † depois de 1689

Nascido em **Macau** em **1642** — Dehergne designa-o por «macaísta» —, partiu para a Europa com o P. Filippo De Marini e entrou na Companhia em **Lisboa**, em **1665**. Embarcou a **15 de Abril de 1666**, ainda não sacerdote (W 1093 chega a dizê-lo chinês), passou **dois anos em Goa** e estava na **China em 1671** (SF IV, 411). Sacerdote depois de **1666**, deixou a Companhia e tornou-se «vigário de vara» na **Cochinchina**, segundo o P. Greslon, que o escreve em **1689**; morreu depois desse ano.

**Fontes.** DEHERGNE, *Répertoire*, n.º 325, p. 135 — [doc 65, p. 135](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p135). Cotes: W [1093](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p57); SF IV, 411; JA 49-IV-63, f. 424v; Pf. [380](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p419)

### 61 · 1666 — Francisco Simões
**`deh-francisco-simoes`** · E. Lisboa **28-X-1666** · n. 8-IX-1650 (naturalidade desconhecida) · † Pequim 5-V-1694

Nasceu a **8 de Setembro de 1650**, de naturalidade que a notícia não regista, e entrou na Companhia a **28 de Outubro de 1666**, embarcando como noviço a **22 de Abril de 1668** (W 1107). Depois das **Índias**, chegou a **Macau em 1690**; esteve em **Nanquim e Shanghai**, no **Kiang-nan**, em **1691**, no **Shantung** em **1692** e em **Chengting (Tcheng-ting fou, Hopei)** em **1693**, de novo no **Kiang-nan em 1694** (Goa 27, 107); doente, foi enviado a **Pequim**. Sacerdote antes de 1681, professou em **Goa, na casa professa, a 2 de Fevereiro de 1685**, e não a 15 de Agosto de 1681, como diz Pfister. Morreu em **Pequim a 5 de Maio de 1694** (JS 116a, 287v), data que HS 49 e 50 adiantam para Junho; os seus nomes chineses eram Kouo T'ien-Tsio e Leang-Kouei.

**Fontes.** DEHERGNE, *Répertoire*, n.º 785, p. 290 — [doc 65, p. 290](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p290). Cotes: W [1107](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p57); SF V, 221, 248; JS 134, 375; JA 49-V-22 f. 145, 150; Goa 27, 107; JS 116a, 287v; SF VI, 131; HS 49, 85v; 50, 48; Lus. 10, 254; Pf. [461](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p500)

### 62 · 1669 — António da Silva
**`deh-antonio-da-silva`** · E. Coimbra **19-III-1669** (Mestre em Artes) · n. Lisboa 13-I-1654 · † Nanquim 6-III-1726

Natural de Lisboa, 13 de Janeiro de 1654, Mestre em Artes; entrou em Coimbra a 19 de Março
de 1669 (Lus. 45, 398). **Embarcou para a China em 1694** (W 1333) e chegou a 4 de Maio de
1696 ao **Kiang-nan**; em **Nanquim, onde era reitor em 1699**. Em 1700 é dado como
**sócio do bispo de Nanquim, D. João de Cícero**; à morte deste foi nomeado **vigário
apostólico de Nanquim** por D. Carlos de Tournon a 1 de Novembro de 1705 — **nunca
sagrado** — e assinou o **Appel de 28 de Maio de 1707**; declarado suspenso por Tournon,
rejeitou a patente de vigário apostólico e retomou o cargo de vigário da vara.
**Vice-provincial em 1711-1714**, em Nanquim. Professou em Coimbra a 15 de Agosto de 1687.
Morreu em **Nanquim a 6 de Março de 1726**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 768, p. 286 — [doc 65, p. 286](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p286). Cotes: W [1333](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p64); JS 134, 380v, 388, 405v; JS 168, 352; JS 175, 79; JS 180, 23; Lus. 11, 46; Pf. [480](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p519); Streit VII, n.º 3946.

### 63 · 1672 — Pedro da Costa †
**`deh-pedro-da-costa-i`** · E. Évora **5-I-1672** · n. Serpa, diocese de Évora 1654 · † Goa 24-X-1696

Natural de **Serpa**, diocese de **Évora**, em **1654**; entrou na Companhia em **Évora a 5 de Janeiro de 1672** e embarcou no *S. Pedro* a **19 de Abril de 1677** (W 1167). Em **1690** passou da província de **Goa** à do **Japão** e encontra-se «na **China**» em **1693** — talvez em Macau. Professou em **Goa a 2 de Fevereiro de 1689** e morreu na mesma cidade a **24 de Outubro de 1696**, como **procurador da vice-província nas Índias** (Goa 27, 116v). O seu nome chinês era Lou Pei-tou.

**Fontes.** DEHERGNE, *Répertoire*, n.º 216, p. 103 — [doc 65, p. 103](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p103). Cotes: Lus. 45, [454](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1675-T1-LUS-45-444.html); W [1167](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p59); JS 26, 45; Lus. 11, 152; HS 49, 221v; Goa 27, 116v.

### 64 · 1673 — José de Almeida
**`deh-jose-de-almeida-ii`** · E. Lisboa **1673** · n. Lisboa 1658 · † Macau 19-I-1740

Natural de **Lisboa**, onde nasceu em **1658** (JS 25, 278 dá 19 de Março de 1663), entrou na Companhia em **1673** (Lus. 46, 196v) e embarcou a **8 de Abril de 1690** (W 1278). Chegou em **1695**; esteve no **Hainan de 1700 a 1704** e em **Macau em 1704**, voltando ao **Cantão em 1712 e 1717**; na perseguição de **1724** partiu para o **Sião**. Sacerdote entre 1685 e 1690, professou os três votos em **Macau a 15 de Agosto de 1699** (JS 25, 276v di-lo coadjutor espiritual, a torto). Morreu em **Macau a 19 de Janeiro de 1740**; os seus nomes chineses — Fan Jo-chô, Lou, Li — são dados como duvidosos.

**Fontes.** DEHERGNE, *Répertoire*, n.º 21, p. 46 — [doc 65, p. 46](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p46). Cotes: Lus. 46, 196v; JS 25, 278; W [1278](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p62); JS 134, 434; Lus. 18, 75; JS 25, 276v; Pf. [558](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p597)

### 65 · 1673 — José Soares
**`deh-jose-soares`** · E. Coimbra **III-1673** · n. Santa Comba Dão (Coimbra) 15-II-1656 · † Pequim 14-IX-1736

Natural de Santa Comba Dão (diocese de Coimbra), 15 de Fevereiro de 1656; entrou em Coimbra
em Março de 1673 — Dehergne **não o encontra nos catálogos de Lus. nem de Goa**, pelo que
a entrada conimbricense assenta na tradição da província. Embarcou no *Santo António* a
4 de Abril de 1680 (W 1197) e chegou a **Macau em 1680**. Em **Shanghai a 10 de Outubro de
1684**, em **Yangchow (1685)** e em **Pequim em 1688**; **reitor do colégio de Pequim**
(1692, 1697) e **vice-provincial da China (1707, 1711, 1717)**; em **1716 na Grande
Muralha**. Assina habitualmente *Josephus Suarez*; o seu endereço em 1709 é «Su lao-ye, Pe
kim, Xun chi muen nui, Tien chu tam». Professou em Pequim a 15 de Agosto de 1690. Morreu
em **Pequim a 14 de Setembro de 1736**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 796, p. 294 — [doc 65, p. 294](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p294). Cotes: W [1197](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p60); JS 199 I, 67, 323; SOCP Inform. lib. 166 vol. II, f. 390; Pf. [399](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p438)

### 66 · 1673 — Manuel Mendes
**`deh-manuel-mendes`** · E. Coimbra **15-III-1673** · n. Soure (Coimbra) 1-I-1656 · † Macau 1-I-1741

Natural de Soure (diocese de Coimbra), 1 de Janeiro de 1656; entrou em Coimbra a 15 de
Março de 1673 (JS 134, 397v). Embarcou a 4 de Abril de 1680 no *S. António* (W 1194) e
chegou à missão a 2 de Outubro de 1684. Em **Nanchang (Nan-tch'ang) de 1685 a 1691**;
depois no **Kiangnan e Shanghai** (1700, 1713); **vice-provincial da China (1714-1722)**;
em Shanghai em 1718 e 1721 (onde estava havia 30 anos). Em 1719 **exilado em Cantão**,
depois em **Macau**; em 1737 no **Seminário de Macau**. Professou em Kanchow a 15 de Agosto
de 1690. Morreu em **Macau a 1 de Janeiro de 1741** (e não em Dezembro de 1743).

**Fontes.** DEHERGNE, *Répertoire*, n.º 545, p. 212 — [doc 65, p. 212](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p212). Cotes: W [1194](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p60); JS 134, 397v, 405v, 434; JS 175, 79; JS 179, 59; Lus. 11, 163; AHU ms 1659, f. 113v; Pf. [398](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p437)

### 67 · 1677 — Francisco Pinto
**`deh-francisco-pinto-i`** · E. Coimbra **27-V-1677** · n. Lousã (Coimbra) 29-V-1662 · † Macau 23-III-1731

Natural da Lousã (diocese de Coimbra), 29 de Maio de 1662; entrou em Coimbra a 27 de Maio
de 1677 (JS 134, 398). Embarcou **não sacerdote** a 26 de Março de 1681 (W 1204). Em **1691
no Chen-si** e depois em **Yenping (Fou-kien)**; em **1692 em Hangchow**; em **1693 no
Ho-pei e no Chan-tong**; em **1699 em Sungkiang**; em **1700 em Chengting fou, destinado ao
Ho-nan**; em **1702 na ilha de Tsung-ming**. **Provincial do Japão (1705-1710)**, censurado
pela Propaganda; **procurador do Japão (1717)** e **vice-provincial do Japão** à morte do
P. Monteiro, de 9 de Janeiro de 1721 a 1722, sendo ao mesmo tempo **vice-visitador**; em
**1725 no Sião**. Professou em «Cinanfu» (Tsinan, Shantung) a 15 de Agosto de 1695. Morreu
em **Macau a 23 de Março de 1731**. Deixou mais de 50 cartas às *Lettres édifiantes*.

**Fontes.** DEHERGNE, *Répertoire*, n.º 642, p. 243 — [doc 65, p. 243](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p243). Cotes: W [1204](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p60); JS 134, 375, 375a, 388, 398; JS 25, 278; Lus. 46, [15](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1678-T1-LUS-46-1.html); 11, 322; AHU ms 1659, f. 112v; Pf. [465](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p504)

### 68 · 1677 — Miguel do Amaral
**`deh-miguel-do-amaral`** · E. Coimbra **1-VII-1677** (Mestre em Artes) · n. Carapito (ou Mangualde), Viseu 13-XII-1657 · † Coimbra 14-XII-1730

Natural de Carapito ou Mangualde (diocese de Viseu), 13 de Dezembro de 1657; entrou em
Coimbra a 1 de Julho de 1677, sendo Mestre em Artes. Embarcou no *Santiago* a 29 de Março
de 1682 (W 1213); em **Goa** e depois em **Macau (1685)**. Em **1691 em Tsinan fou
(Shantung)**, em **1692 em Chengting fou (Hopei)**, em **1693 no Fukien**. Em **1694
enviado à Europa como procurador para defender os bispos portugueses**; em **Roma** c.
Agosto de 1695 e a pregar em Portugal. Embarcou de novo em **1699** (W 1397a). **Provincial
do Japão duas vezes (1702-1704 e 1710-1718)**; **visitador da província de Goa** (30 de
Março de 1704 e de 26 de Outubro de 1707 a 29 de Agosto de 1709). D. João V propô-lo a
9 de Outubro de 1711 como **bispo de Foochow**, mas o Papa recusou criar o novo bispado.
Em 1714, de volta a Goa, deixa o P. José Monteiro como vice-provincial do Japão; é de novo
vice-provincial do Japão em 1719-20. Chamado à Europa em 1722, chegou a Lisboa a 1 de
Outubro de 1725. Morreu em **Coimbra a 14 de Dezembro de 1730**. Deixou uma *Descrição de
Macau* (Vat. Miro 114).

**Fontes.** DEHERGNE, *Répertoire*, n.º 33, p. 49 — [doc 65, p. 49](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p49). Cotes: W [1213](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p61), 1397a; JS 25, 246; JS 134, 375, 375a; JS 175, 256, 350; JS 178, 433; Lus. 47, 303; 48, 13; Pf. [462](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p501)

### 69 · 1678 — Joachim Calmes
**`deh-joachim-calmes`** · E. Coimbra **1678** · n. Hamburgo 1652 · † Hainan 9-X-1686

Alemão, natural de Hamburgo, 1652; **mercador protestante vindo a Lisboa, converteu-se e
entrou na Companhia em 1678 (em Portugal)** — Lus. 46, 60, onde aparece como «Kalmes».
Embarcou a 29 de Março de 1682 (W 1214) e chegou a **Macau em Agosto de 1684**; trabalhou
na **missão do Kwangtung** e em **1685 no Hainan**. Morreu na **ilha de Hainan a 9 de
Outubro de 1686** (não consta de HS). O seu túmulo está descrito em *Tassiyang kuo*,
Lisboa, t. 2 (1901), p. 736.

**Fontes.** DEHERGNE, *Répertoire*, n.º 130, p. 79 — [doc 65, p. 79](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p79). Cotes: W [1214](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p61); Lus. 46, [60](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1681-T1-LUS-46-52.html); SF VI, 33, 900; JS 26, 40v; Pf. [397](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p436)

### 70 · 1678 — António Simões †
**`deh-antonio-simoes-i`** · E. Coimbra **1678** · n. Rio de Galinhas (Coimbra) 1661 · † ?

Natural de «Rio de Galinhas» (diocese de Coimbra), 1661; entrou em Coimbra em 1678
(Lus. 46, 73) — o catálogo trienal de 1678 (Lus. 46, f. 8v, n.º 237) lista-o entre os
noviços do Colégio de Coimbra, com «4 meses de Companhia». Embarcou **não sacerdote** no
*Santiago* a 29 de Março de 1682 (W 1221); chegada em 1682 ou 1683. Em **Chengting
(Tcheng-ting fou, Hopei) antes de 1696**, em **Nanchang (Nan-tch'ang fou, Kiangsi) em
1710** e em **Pequim em 1748** (Krahl, 85 n.). **Dehergne adverte**: esta notícia «exigiu
longas pesquisas» e «coloca mais de um problema» — a vinda à China só é apoiada por
LEP III, 7, Pf. 397 e Krahl 85 n., e ele **não se encontra** nos catálogos da China de
1688 a 1751, nem nos do Japão nem nos de Goa. A identificação fica em aberto.

**Fontes.** DEHERGNE, *Répertoire*, n.º 782, p. 289 — [doc 65, p. 289](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p289). Cotes: W 1221; Lus. 46, [73](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1681-T1-LUS-46-52.html), [8v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1678-T1-LUS-46-1.html); Pf. [397](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p436)

### 71 · 1678 — Diogo Vidal
**`deh-diogo-vidal`** · E. Lisboa **11-II-1678** · n. Cerradas, diocese de Lisboa 23-IV-1660 · † costa da Guiné 23-V-1704

Natural de **Cerradas**, diocese de **Lisboa** (talvez Rio de Mouro), nasceu a **23 de Abril de 1660** e entrou na Companhia em **Lisboa a 11 ou 12 de Fevereiro de 1678** (Lus. 46, 15). Embarcou em **1684** (W 1235) e chegou a **Macau em 1688** — a base regista 1668, data incompatível com a entrada —; esteve no **Fukien**, em **1690** na missão do **Kouang-tong** e, em **1692**, foi nomeado pelo bispo de Macau **vigário de vara do Kwangtung e do Kwangsi**. A **9 de Janeiro de 1693** estava em **Kweilin (Kouang-si)** e em **1694 no Tonquim**, onde foi preso em **1696** e exilado em **1701**; em **1702** foi enviado a **Roma como procurador da China e do Japão** e em **1704 embarcou para o Japão** (W 1475a). Professou em **Hien, no Tonquim, a 24 de Fevereiro de 1695**, e morreu durante a viagem, na **costa da Guiné, a 23 de Maio de 1704**; era filho de Domingos dos Santos Vidal e de Maria da Silveira.

**Fontes.** DEHERGNE, *Répertoire*, n.º 884, p. 328 — [doc 65, p. 328](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p328). Cotes: JS 134, 371; Lus. 46, [15](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1678-T1-LUS-46-1.html); W [1235](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p61); SF IV, 280; JA 49-V-22 f. 116; JS 25, 232v; Lus. 11, 326; W [1475a](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p69); Pf. [458](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p497)

### 72 · 1678 — Manuel Osório
**`deh-manuel-osorio-i`** · E. Coimbra **15-II-1678** · n. Lamego 5-III-1663 · † Macau 14-VIII-1710

Natural de Lamego, 5 de Março de 1663 (não de Carapito, como diz JS 134, 398); entrou em
Coimbra a 15 de Fevereiro de 1678. Embarcou **não sacerdote** em 1685 (W 1240) e chegou a
**Macau em 1691**; em **Pequim em 1692**; em **1700 destinado a «Cancheu do Kiangsi»
(Kanchow)**. Em **1704 reitor do colégio de Macau** e **vice-provincial do Japão
(1704-1705)**, por o provincial, Miguel do Amaral, ter sido nomeado visitador de Goa; em
**1705 procurador da província do Japão em Macau**. Professou em Pequim («in Ecclesia B.M.V.
a Nativitate») a 15 de Agosto de 1695. Morreu em **Macau a 14 de Agosto de 1710**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 600, p. 228 — [doc 65, p. 228](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p228). Cotes: W [1240](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p61); JS 134, 398; JS 172, 2; JS 25, 256v; Lus. 46, [60](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1681-T1-LUS-46-52.html); 11, 318; AHU ms 1659, f. 111v; Pf. [464](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p503)

### 73 · 1680 — Carlos de Resende
**`deh-carlos-de-resende`** · E. Lisboa **18-II-1680** · n. Lisboa 4-XI-1664 · † Pequim 5-II-1746

Natural de **Lisboa**, **4 de Novembro de 1664**, Mestre em Artes — *Resende* é a ortografia moderna do nome, que os catálogos escrevem Rezende —; entrou na Companhia em **Lisboa a 18 de Fevereiro de 1680** (JS 134, 398). Embarcou em **1695** (W 1342) e chegou a **13 de Novembro de 1696**; passou **28 anos em Chengting (Tcheng-ting fou)** e **22 em Pequim**. Em **1711** tentou ir ao **Leão-tong**, que tinha 3.000 cristãos sem sacerdotes, e a **9 de Outubro de 1711** D. João V propô-lo para **bispo de Sian (Si-ngan fou)**, bispado que o Papa recusou criar. Foi **vice-provincial da China de 1722 a 1725** e estava em **Pequim em 1725**; professou em **Chengting a 15 de Março de 1699** e morreu em **Pequim a 5 de Fevereiro de 1746**. Dehergne nota que *Resende* é a ortografia moderna do nome, que os catálogos escrevem Rezende.

**Fontes.** DEHERGNE, *Répertoire*, n.º 674, p. 252 — [doc 65, p. 252](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p252). Cotes: JS 134, 412, 398, 435, 422a; Lus. 46, [71v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1681-T1-LUS-46-52.html); W [1342](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p65); JS 174, 108; SF V, 714; Goa 27, 117; Lus. 12, 64; Pf. [483](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p522)

### 74 · 1680 — João Pereira
**`deh-joao-pereira-ii`** · E. Évora **24-III-1680** · n. Redondo 24-V-1663 · † Macau 10-I-1738

Natural do **Redondo**, diocese de **Évora**, **24 de Maio de 1663**; entrou na Companhia em **Évora a 24 de Março de 1680** (JS 25, 278) e embarcou **para a China em 1695** (W 1343), chegando em **1696**. Missionou no **Hainan** e em **Sin-houei** e em **1704** estava no **colégio de Macau**; foi **vice-provincial do Japão em 1717-1719**, em Macau, e em **1722 estava no Cantão**. **Exilado em 1725**, retirou-se para o **Sião** e voltou a **Macau em 1732 como mestre dos noviços**; professou a **2 de Fevereiro de 1699** e morreu em **Macau a 10 de Janeiro de 1738**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 621, p. 237 — [doc 65, p. 237](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p237). Cotes: JS 25, 278; Lus. 46, [72](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1681-T1-LUS-46-52.html); W [1343](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p65); JS 25, 254; JS 25, 272; Goa 27, 117; JS 25, 275; Pf. [483](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p522)

### 75 · 1680 — Luís de França
**`deh-luis-de-franca`** · E. Lisboa **25-VIII-1680** · n. Lisboa 25-VIII-1665 · † Goa 1708

Natural de **Lisboa**, **25 de Agosto de 1665**; entrou na mesma cidade a **25 de Agosto de 1680** (JS 134, 406) e embarcou **para a China em 1695** (W 1344). Entrou na missão a **13 de Outubro de 1696** (JS 134, 406; outra data, 13 de Novembro), em **Tsinan fou, no Shantung**, e em **1700** era **procurador da vice-província em Macau** (JS 19, 176v). Em **1706** partiu para **Roma** com autorização do **Patriarca de Tournon**, que lhe ordenou ganhar a cidade; professou em **Macau a 21 de Julho de 1701**. Morreu em **Goa em 1708** (JS 173, 264), ainda que outra tradição o faça morrer nas Índias em 1710; JS 171, 165 diz que foi «ejectus».

**Fontes.** DEHERGNE, *Répertoire*, n.º 332, p. 138 — [doc 65, p. 138](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p138). Cotes: JS 134, 406; W [1344](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p65); JS 19, 176v; JS 134, 388v; Goa 27, 117; Lus. 12, 151; JS 173, 264; JS 171, 165; Pf. [482](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p521)

### 76 · 1681 — Inácio Lopes †
**`deh-inacio-lopes`** · E. Coimbra **1681** · n. Braga 21-XII-1662 · † ?

Natural de Braga, 21 de Dezembro de 1662; entrou em 1681 (Lus. 46, 127). Em **1693 estava
no primeiro ano de Teologia em Coimbra**. Embarcou em **1694, já sacerdote** (W 1336), e
«solvit in Indiam ad provinciam Sinensem» (JS 134, 378v). **Não figura no catálogo da
China de 1697** (JS 134, 380), nem se conhece a data da morte. A presença chinesa fica
numa única indicação de destino — daí a marca †.

**Fontes.** DEHERGNE, *Répertoire*, n.º 489, p. 193 — [doc 65, p. 193](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p193). Cotes: W [1336](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p64); Lus. 46, [127](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1685-T1-LUS-46-119.html); JS 134, 378v, 380.

### 77 · 1681 — Francisco da Silva
**`deh-francisco-da-silva-i`** · E. Coimbra **1681** · n. Lamego 1665 · † ?

Natural de Lamego, 1665; entrou em Coimbra em 1681 — «se é bem ele», diz Dehergne; o
*Catalogus Primus* de 1681 (Lus. 46, f. 62) lista «Francisco da Silva, de Lamego e sua
diocese, 17 anos, começa o 1.º ano de provação» entre os noviços do Colégio de Coimbra
(confiança alta). Em **1692 em Nanquim, Soochow, Shanghai e Sungkiang** — mas o projecto
anota que há **confusão com o P. Francisco Simões**. Em **1702 acompanha o P. Posateri**,
que vai ser sagrado em Macau; em **1724 no Kiang-nan, exilado na perseguição** (Pfister).
Em 1700 e 1701 era ainda **escolástico em Goa** (JS 25, 246v). Dehergne estranha que não
apareça nos catálogos da China de 1691, 1692, 1702 e 1706, nem nos do Japão de 1685 e 1691.
A data da morte é desconhecida.

**Fontes.** DEHERGNE, *Répertoire*, n.º 773, p. 287 — [doc 65, p. 287](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p287). Cotes: Lus. 46, [62](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1681-T1-LUS-46-52.html), [126v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1685-T1-LUS-46-119.html); JS 25, 246v; 26, 55, 134; Pf. [465](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p504)

### 78 · 1681 — António de Barros
**`deh-antonio-de-barros`** · E. Coimbra **12-VI-1681** · n. Arcos de Valdevez (Braga) 21-X-1664 · † rio Âncora 2-I-1708

Natural de Arcos de Valdevez (diocese de Braga), 21 de Outubro de 1664; entrou em Coimbra
a 12 de Junho de 1681 (JS 134, 398v; Lus. 46, 127). Embarcou em **1694** (W 1335) e chegou
a **Goa em 1694**; em **Pequim em Outubro de 1697**; em **1700 em Sian (Si-ngan fou)**; em
**Julho de 1701 em Pequim**. **K'ang-hi envia-o a Roma**: deixa Pequim a 17 de Outubro de
1706 e Cantão a 4 de Janeiro de 1707. Professou em Pequim a 3 de Dezembro de 1701. Morreu
a **2 de Janeiro de 1708** (ou 20 de Janeiro), **num naufrágio à entrada do rio Âncora,
em Caminha**, em frente da sua terra (Franco, *Synopsis*, p. 431).

**Fontes.** DEHERGNE, *Répertoire*, n.º 81, p. 63 — [doc 65, p. 63](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p63). Cotes: W [1335](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p64); Lus. 46, [127](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1685-T1-LUS-46-119.html); 12, 127; JS 134, 398v; JS 170, 326; Goa 27, 110; SF V, 518; VI, 678; Pf. [485](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p524)

### 79 · 1681 — António da Costa
**`deh-antonio-da-costa-iii`** · E. Lisboa **2-XI-1681** · n. Lisboa 1662 · † Goa (colégio) 4-V-1734

Natural de **Lisboa**, **1662**; entrou na Companhia em **Lisboa a 2 de Novembro de 1681** (Lus. 46, 281) e embarcou em **1695** (W 1345). Em **Outubro de 1697** estava em **Shanghai**, em **1698 em Soochow**, em **1700 em «Cham xo»** (JS 134, 388v) e depois em **Macau**, por motivo de saúde; de **1713 a 1720** esteve em **Kanchow** (JS 175, 79). Em **1731** passou à província de **Goa** (Goa 27, 161v) e morreu no **colégio de Goa a 4 de Maio de 1734** — e não depois de 1747, no Kiangnan, como supõe Pfister. O seu nome chinês era Pi Ngan, ou Pi Ngan-to Teng-Yong.

**Fontes.** DEHERGNE, *Répertoire*, n.º 207, p. 101 — [doc 65, p. 101](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p101). Cotes: JS 174, 261; Lus. 46, [281](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1693-T1-LUS-46-245.html); W [1345](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p65); JS 134, 388v; JS 175, 79; Goa 27, 161v; Goa 27, 117; Goa 27, 165v; HS 53a, 6; Pf. [486](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p525)

### 80 · 1681 — João Baptista
**`deh-joao-baptista`** · E. Coimbra **12-XI-1681** · n. Ansião (Coimbra) 23-VII-1658 · † Macau 28-II-1714

Natural de **Ansião** (diocese de Coimbra), 23 de Julho de 1658 — identificação do projecto,
contra a de Dehergne, que preferia um homónimo do **Bombarral** (n. 1654, E. 20-III-1671);
o homónimo do Bombarral encontra-se em Roma depois da data de partida para a Índia em 1694,
pelo que a identificação com o ansião, compatível com Pfister, é a que se segue. Entrou em
Coimbra a 12 de Novembro de 1681. Embarcou em **1694** (W 1331) e chegou à missão a 3 de
Dezembro de 1695. Em **1699 em Nankin, Chenkiang (Tchen-kiang) e Tanyang (Kiang-nan)**;
**reconstrói a igreja de Hangchow** (RBS 299); em **1701 em Shanghai**; em **1704
procurador da vice-província, em Macau**. Professou a 2 de Fevereiro de 1692 (c. spir.).
Morreu em **Macau a 28 de Fevereiro de 1714**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 71, p. 61 — [doc 65, p. 61](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p61). Cotes: W [1331](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p64); Lus. 46, [347](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1696-T2-LUS-46-350.html); JS 134, 399, 406, 412; JS 25, 271v; Pf. [477](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p516); RBS 299.

### 81 · 1682 — Manuel da Mata
**`deh-manuel-da-mata`** · E. Coimbra **4-II-1682** · n. Lisboa 10-X-1667 · † Macau 25-VIII-1724

Natural de Lisboa, 10 de Outubro de 1667; entrou em Coimbra a 4 de Fevereiro de 1682
(Lus. 46, 127v; e não em 1683, como diz JS 134, 399). **Embarcou para a China em 1694**
(W 1330) e chegou a **Macau em Outubro de 1697**; em **Shanghai em 1698** e em **1700 em
Changshu (Tch'ang-chou) e Shanghai**; depois em **Nanquim**; **exilado em Cantão a 2 de
Abril de 1707** e depois em Macau; em 1721-1722, da vice-província da China mas residente
na província do Japão (em Macau). Sacerdote antes de 1694 e professou em «Chinkiam»
(Tchen-kiang) a 20 de Fevereiro de 1701. Morreu a **25 de Agosto de 1724**, sepultado no
dia seguinte em Macau.

**Fontes.** DEHERGNE, *Répertoire*, n.º 529, p. 207 — [doc 65, p. 207](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p207). Cotes: W [1330](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p64); Lus. 46, [127v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1685-T1-LUS-46-119.html); 12, 133; JS 134, 378v, 388v, 399; JS 25, 277v; JS 177, 471; AHU ms 1659, f. 112; Pf. [490](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p529)

### 82 · 1684 — António Lopes, júnior †
**`deh-antonio-lopes-junior`** · E. Coimbra **25-XII-1684** · n. Coimbra V-1669 (bapt. 12-V-1669) · † Macau 10-IV-1699

Natural de Coimbra, nascido em Maio de 1669 (baptizado a 12 de Maio, segundo Lus. 46,
129v); entrou em Coimbra a 25 de Dezembro de 1684 (Lus. 46, 129v). **Embarcou em 1695 para
a China** (W 1346) e chegou em **1696** (JS 134, 378v). Sacerdote em 1696. Morreu em
**Macau a 10 de Abril de 1699** — a presença chinesa é apenas a chegada e a estadia em
Macau, sem lugar nomeado no continente.

**Fontes.** DEHERGNE, *Répertoire*, n.º 485, p. 192 — [doc 65, p. 192](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p192). Cotes: W [1346](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p65); Lus. 46, [129v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1685-T1-LUS-46-119.html); JS 134, 378v; HS 49, 24v; 50, 58; AHU ms 1659, f. 110v; Pf. [482](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p521)

### 83 · 1686 — Leonardo Teixeira †
**`deh-leonardo-teixeira`** · E. Coimbra **3-III-1686** · n. Chaves 1670 · † ?

Natural de Chaves, 1670 («Lusitanus Transmontanus», JS 25, 236v); entrou em Coimbra a 3 de
Março de 1686. Embarcou **não sacerdote** a 8 de Abril de 1690 (W 1281). O **catálogo do
Japão diz que partiu na missão da China em 1696** (JS 25, 233v); em **1697 estava no Sião**,
onde em 1699 se torna **superior**. **Saiu da Companhia** (JS 19, 190, carta de 1704).
A presença chinesa reduz-se à partida «de China» em 1696 — daí a marca †.

**Fontes.** DEHERGNE, *Répertoire*, n.º 836, p. 305 — [doc 65, p. 305](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p305). Cotes: W [1281](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p63); JS 25, 233v, 236v; JS 19, 190; M 851, 299; AHSI 22 (1953), 202; Pf. [484](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p523)

### 84 · 1686 — Domingos Magalhães
**`deh-domingos-magalhaes`** · E. Lisboa **15-VI-1686** · n. Unhão, diocese de Braga 25-I-1670 · † perto de Sungkiang 24-X-1722

Natural de **Unhão**, diocese de **Braga** («Bracharensis»), **25 de Janeiro de 1670**; entrou na Companhia em **Lisboa a 15 de Junho de 1686**. Embarcou em **1694** (W 1332) e chegou a **1 de Maio de 1699**; em **1700** estava em **Shanghai** e em **Sungkiang, no Kiang-sou**. Em **1720** abriu em **Sungkiang** uma escola com 24 alunos, 10 dos quais cristãos em **1721**; professou em «Xam hay» (**Shanghai**) a **2 de Fevereiro de 1709**. Morreu a **24 de Outubro de 1722**, perto de **Sungkiang** — Mendes escreve 22 ou 23 de Outubro (JS 179, 252v).

**Fontes.** DEHERGNE, *Répertoire*, n.º 505, p. 199 — [doc 65, p. 199](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p199). Cotes: JS 134, 399v; Lus. 46, 199; W [1332](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p64); JS 134, 407v; JS 134, 437; Lus. 13, 118; JS 179, 252v; HS 50, 116v; 51, 80; Pf. [537](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p576)

### 85 · 1688 — João de Sá
**`deh-joao-de-sa`** · E. Lisboa **26-III-1688** · n. Sabugal, diocese de Lamego 1672 · † Macau 11-I-1731

Natural de **Sabugal**, diocese de **Lamego**, **1672**; entrou na Companhia em **Lisboa a 26 de Março de 1688** (JS 134, 407; Goa 25, 342v) e, segundo JS 199 I, 83, teria embarcado com o P. Spinola em **1682** — data duvidosa, pois não consta de Wicki. Estava em **Macau a 18 de Julho de 1694** e em **Foochow (Fukien) de Abril de 1699 a 1703**; passou **20 anos em «Su cheu»** (**Soochow, Kiangnan**), de **1705 a 1725**. **Exilado a 11 de Março de 1726**, chegou a **Cantão a 21 de Abril** e depois a **Macau**; foi **vice-provincial da China de 1725 a 1728** e fundou em Macau a **residência de S. José**, destinada aos padres e irmãos da vice-província. Professou em **Nanquim a 8 de Setembro de 1705** e morreu em **Macau a 11 de Janeiro de 1731**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 733, p. 274 — [doc 65, p. 274](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p274). Cotes: JS 134, 407; Goa 25, 342v; JS 199 I, 83; SF VI, 134; JS 134, 389; JS 171, 352; Lus. 12, 289; HS 50, 133v; Goa 27, 107; Pf. [484](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p523)

### 86 · 1690 — José Pereira
**`deh-jose-pereira`** · E. Lisboa **14-I-1690** · n. Lisboa 29-I-1674 · † Macau 12-V-1731

Natural de **Lisboa**, **29 de Janeiro de 1674** (e não 22 de Janeiro de 1670, como diz JS 25, 280); entrou na Companhia em **Lisboa a 14 de Janeiro de 1690** e embarcou **não sacerdote em 1695**, destinado à **China** (W 1350), chegando a **17 de Abril de 1698**. Missionou em **Yen-ping (Fukien) de 1699 a 1706**, em **Foochow em 1706** e em **Tchen-kiang (Kiangsu) em 1707**; **exilado em Cantão a 2 de Abril de 1707**, passou depois a **Macau**, e estava no **Cantão em 1712 e 1717**. Acompanhou **D. Mezzabarba como intérprete, de Macau a Pequim, ida e volta, em 1720-1722**; em **1724** estava em **Shanghai** e depois no **Tonquim**. Sacerdote na província de **Goa a 28 de Dezembro de 1696**; professou em **Tchen-kiang a 27 de Março de 1707** e morreu em **Macau a 12 de Maio de 1731**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 622, p. 237 — [doc 65, p. 237](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p237). Cotes: Lus. 46, [269v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1693-T1-LUS-46-245.html); JS 25, 280; W [1350](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p65); JS 134, 378v; SF V, 529, 582; Goa 27, 119b; Lus. 13, 48; JS 181, 38; Pf. [492](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p531)

### 87 · 1690 — João Duarte
**`deh-joao-duarte`** · E. Lisboa **17-VII-1690** · n. Lisboa 27-XI-1671 · † Macau 6-I-1752

Natural de **Lisboa**, **27 de Novembro de 1671** (ou 17 de Novembro, JS 134, 435); entrou na Companhia a **17 de Julho de 1690** (1689, segundo JS 134, 435) e embarcou em **1696** (W 1361), chegando a **22 de Abril de 1700**. Em **1703** estava no **Hunan** e em **1704 em Siangtan, no Hunan**; em **1725 no Hukwang** e ainda ali em **1740**. Foi **vice-provincial da China em 1728-1729** e **provincial do Japão de 1741 a 1746**; professou em **Sian tan hien a 15 de Agosto de 1706**, assinando *Joannes Eduardus*. Morreu em **Macau a 6 de Janeiro de 1752**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 266, p. 118 — [doc 65, p. 118](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p118). Cotes: JS 134, 399v; JS 134, 435; W [1361](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p65); JS 199 I, 116v; JS 134, 422a; Lus. 13, 19; HS 53a, 75; Pf. [558](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p597)

### 88 · 1691 — Domingos de Brito
**`deh-domingos-de-brito`** · E. Évora **28-II-1691** · n. Vimieiro, diocese de Évora 14-XI-1674 · † 6-VIII-1742

Natural de **Vimieiro**, diocese de **Évora**, **14 de Novembro de 1674** (8 de Novembro, dizem JS 25, 278 e 281); entrou na Companhia em **Évora a 28 de Fevereiro de 1691** e embarcou em **1699** (W 1398), fazendo missão na **China de 1701 a 1727**, no **Cantão**, em **Fatshan** e no **Kwangsi**. Em **1707** foi nomeado «vigário forâneo» do Kwangtung e do Kwangsi e em **Outubro de 1708** era **superior da residência de Cantão**; a **9 de Outubro de 1711** D. João V — o texto diz «Jean VI», gralha — propô-lo para **bispo de Wuchang (Wou-tch'ang fou)**, bispado a criar, que o Papa recusou. Em **1712** estava em **Fatshan** e a **12 de Setembro de 1717** partiu para **Macau**; de **1720 a 1726** esteve em **Shanghai** e em **Kiating (Kiangnan)**, foi **provincial do Japão em 1725-1728 e 1734-1741** e **vice-provincial do Japão em 1728-1730**. Professou no **Cantão, na igreja de Ty-lo-pu, a 14 de Setembro de 1708**, e morreu a **6 de Agosto de 1742**, sem que a notícia registe o lugar.

**Fontes.** DEHERGNE, *Répertoire*, n.º 116, p. 75 — [doc 65, p. 75](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p75). Cotes: Lus. 64, 271; W [1398](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p66); JS 134, 434; JS 170, 355v; SF V, 714; JS 179, 59; Lus. 13, 69; Pf. [563](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p602)

### 89 · 1691 — Marcos Silveiro
**`deh-marcos-silveiro`** · E. Lisboa **22-XI-1691** · n. Estremoz (diocese de Évora) 25-IV-1675 · † Goa 5-IX-1756

Natural de Estremoz, na diocese de Évora, nasceu a **25 de Abril de 1675** e entrou em **Lisboa a 22 de Novembro de 1691**. Chegou ao **Tonquim em 1701** e esteve em **«Queylin», Kweilin, no Kouang-si, de 1704 a 1706**; em **1712** estava em **Goa** como **procurador do Japão** e em **1725 foi exilado para o Sião**. Em **1729** era **provincial do Japão em Macau**, como substituto do P. Domingos de Brito, partido para a Cochinchina; em **1738** estava em **Pequim, superior da residência portuguesa**, e foi também **sócio do provincial de Goa**, achando-se de novo em **Goa em 1753**. Sacerdote em **1699, nas Índias**, professou em **Macau a 15 de Agosto de 1709**, «in Ecclesia Matris Dei», e morreu em **Goa a 5 de Setembro de 1756**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 781, p. 289 — [doc 65, p. 289](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p289). Cotes: Lus. 36, 275v; JA 49-V-27 f. 284; JS 25, 272; JS 26, 47; Goa 25, 373; Lus. 13, 133; HS 53a, 98; Pf. [606](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p72)

### 90 · 1692 — António de Magalhães
**`deh-antonio-de-magalhaes`** · E. Coimbra **19-X-1692** · n. Cortiços (Viseu) 1677 · † Pequim 24-III-1735

Natural de Cortiços (diocese de Viseu), 1677; entrou em Coimbra a 19 de Outubro de 1692.
Embarcou **não sacerdote** em 1696 (W 1363). Em **1700 no Afeganistão**; na **China em
1705**; em **Pequim em 1716**; **embaixador em Portugal, 1721-1725**; embarcou de novo para
a China em **1725** (W 1686a) e **voltou a Pequim a 19 de Novembro de 1726**, com o
embaixador português Metello, sendo recebido por Yong-tcheng a 24 de Novembro. Sacerdote
c. 1705, em Macau (JS 134, 413v); professou em «Xamhai» (Shanghai) a 2 de Fevereiro de
1711. Morreu em **Pequim a 24 de Março de 1735**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 504, p. 199 — [doc 65, p. 199](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p199). Cotes: W [1363](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p65), 1686a; Lus. 13, 153; JS 134, 413v; JS 180, 230v; JS 199 I, 285v; Pf. [610](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p76); Heras, *The Jesuits in Afghanistan* (1935).

### 91 · 1692 — Cristoforo Fiori
**`deh-cristoforo-fiori`** · E. Lisboa **6-XI-1692** · n. naturalidade desconhecida, 6-I-1672

Irmão coadjutor italiano, nascido a **6 de Janeiro de 1672**; a notícia dá a entrada em **Goa, em 1691**, e em **Lisboa a 6 de Novembro de 1692**. Embarcou como **noviço em 1692** (W 1321) e chegou a **Macau a 21 de Julho de 1694** e, no fim de Outubro do mesmo ano, a **Pequim**. O catálogo de 1697 di-lo «nunc Macao», **prefeito do Seminário e pintor**; saiu da Companhia a **16 de Outubro de 1705**. Desconhecem-se o lugar e a data da morte.

**Fontes.** DEHERGNE, *Répertoire*, n.º 317, p. 133 — [doc 65, p. 133](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p133). Cotes: JS 25, 243, 253; W 1321; JS 168, 369; JS 25, 259; Pf. [475](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p514)

### 92 · 1692 — João Francisco Cardoso
**`deh-joao-francisco-cardoso`** · E. Lisboa **22-XII-1692** · n. Porto de Mós (diocese de Leiria) 13-VI-1677 · † Pequim 14-VIII-1723

Natural de Porto de Mós, na diocese de Leiria, nasceu a **13 de Junho de 1677** e entrou em **Lisboa a 22 de Dezembro de 1692**. Embarcou em **1708 para o Malabar** (W 1511), partindo de Lisboa em **Março de 1710** e chegando a **Macau em Outubro**, como **portador de presentes do rei de Portugal a K'ang-hi**; entrou na **China em 1710** e em **Julho de 1711** estava em **Pequim**. Foi **levantar as cartas das províncias**: o **Shantung em 1711**, depois o **Shansi-Shensi**, o **Kiangsi**, o **Kwangtung** e o **Kwangsi**. Professou em **Pequim a 25 de Fevereiro de 1716** — assina então «Franciscus Cardozo», sem o «João» — e morreu em **Pequim a 14 de Agosto de 1723**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 141, p. 82 — [doc 65, p. 82](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p82). Cotes: JS 174, 73; JS 173, 299; JS 77, 66; JS 179, 256; Lus. 46, [326](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1696-T1-LUS-46-319.html); W [1511](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p70); Lus. 13, 410; HS 50, 116v; HS 51, 138; Pf. [623](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p89)

### 93 · 1693 — Antão Dantas
**`deh-antao-dantas`** · E. Coimbra **III-1693** (10/16-III ou 21-X) · n. Porto 2-XI-1674 · † Goa 22-V-1721

Natural do Porto, 2 de Novembro de 1674; entrou em Coimbra em Março de 1693 (Lus. 58 II,
559; JS 134 dá 10/16 de Março, JS 26 e outra série 21 de Outubro). **Embarcou como noviço
em 1694** (W 1338) e **chegou à missão da China em Outubro de 1699, ao Kwangtung** (JS 25,
257). Em **1705 em Macau**; em **1707 em Manila**; em **1712 em Macau**; em **1715 «Goam
rediit ubi incorporandus»**, passando à província de Goa (JS 177, 472). Professou em Macau
a 15 de Agosto de 1711. Morreu em **Goa a 22 de Maio de 1721**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 235, p. 108 — [doc 65, p. 108](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p108). Cotes: W 1338; Lus. 58 II, 559; 13, 151; JS 134, 378v, 407v, 413; JS 25, 257; JS 177, 472; Pf. [537](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p576)

### 94 · 1693 — António Ferreira
**`deh-antonio-ferreira`** · E. Lisboa **20-III-1693** · n. Lisboa 9-X-1671 · † Goa 27-I-1743

Natural de Lisboa, nasceu a **9 de Outubro de 1671** e entrou em **Lisboa a 20 de Março de 1693**. Embarcou **ainda não sacerdote, para a China, em 1695** (W 1351) e chegou à **China a 17 de Novembro de 1704**; em **1707** estava em **Chinkiang (Tchen-kiang fou)** e a **2 de Abril de 1707 foi exilado para Cantão**, passando depois a **Macau**. Em **1712** estava em **Cantão**, em **1722** em **Goa** e em **1724** era **procurador da vice-província da China em Goa**, onde ainda se encontrava em **1741**. Sacerdote em **1699, nas Índias**, professou em **Cantão a 15 de Agosto de 1710**, na igreja «Ti-lo-pu dicta» (assinando «Ant. Ferreyra»), e morreu em **Goa a 27 de Janeiro de 1743**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 298, p. 128 — [doc 65, p. 128](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p128). Cotes: Goa 26, 135v; W [1351](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p65); SF V, 529, 582; Goa 27, 152; JS 134, 435; Lus. 13, 138; Goa 25, 373; HS 53a, 46; Pf. [606](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p72)

### 95 · 1693 — Manuel Teles
**`deh-manuel-teles`** · E. Lisboa **24-VIII-1693** · n. Arraiolos (diocese de Évora) 26-V-1676 · † Luichow 30-X-1715

Natural de Arraiolos, na diocese de Évora, nasceu a **26 de Maio de 1676** e entrou em **Lisboa a 24 de Agosto de 1693**; «Teles» é a forma moderna, que se encontra escrita **Telles (Tellez)**. Embarcou **não sacerdote em 1699** (W 1399) e chegou a **12 de Outubro de 1704**; em **1704** estava em **Luichow e no Hainan** e em **1712 em Fatshan**. Sacerdote em **1699, nas Índias**, professou em **Fatshan a 15 de Agosto de 1709**, na igreja de S. José («Fo xan in eccl. Divi Josephi»), onde assina «Emm. Telles». O lugar e a data da morte são discutidos: **30 de Outubro de 1715, em Luichow (Lei-tcheou fou)**, segundo uns, mas outros dão **5 de Abril de 1718, no Tonquim**, e **1717** (SF VI, 734).

**Fontes.** DEHERGNE, *Répertoire*, n.º 838, p. 306 — [doc 65, p. 306](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p306). Cotes: Lus. 46, [341v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1696-T1-LUS-46-319.html); W [1399](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p66); JS 25, 254v; JS 25, 266v; Goa 25, 373; Lus. 13, 119; HS 50, 102v; HS 51, 90; HS 50, 107; HS 51, 91; SF VI, 734; Pf. [607](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p73)

### 96 · 1693 — Manuel Ribeiro, sénior
**`deh-manuel-ribeiro-senior`** · E. Coimbra **30-X-1693** · n. Évora 1676 · † depois de 1734

Natural de Évora, 1676; entrou em Coimbra a 30 de Outubro de 1693 (Goa 27, 129v). Embarcou
**não sacerdote em 1695** (W 1353) **ou 1696** (W 1362) para a China; em 1695 era **noviço
em Goa** e em **1697 estava em Macau**. Em **1711 no Hainan**; em **1712 em «Lui-cheu»
(Lui-tcheou)**; em **1717 em Cantão**; em **1720 em Lui-tcheou e Hainan** (JS 178, 380v).
Segundo JS 134, 434, **«fecit missionem in Sinis ab anno 1708 ad 1731»**, e em **1734 era
ainda missionário na China**. Sacerdote a 28 de Dezembro de 1696 na província de Goa (Goa
27, 119b). Morreu depois de 1734. Dehergne pergunta se será o missionário de «Lui-cheu»
que em 1724 assina ou é chamado **Miguel Ribeyro** (AN: K 1375 n.º 177).

**Fontes.** DEHERGNE, *Répertoire*, n.º 679, p. 255 — [doc 65, p. 255](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p255). Cotes: W [1353](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p65), 1362; JS 134, 434; JS 178, 380v; JS 25, 267v; Goa 27, 119b, 129v; Pf. [490](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p529)

### 97 · 1694 — Matias Rodrigues †
**`deh-matias-rodrigues`** · E. Coimbra **30-I-1694** · n. Coimbra 1675 · † ?

Natural de Coimbra, 1675; entrou a 30 de Janeiro de 1694 (JS 134, 383). **Embarcou não
sacerdote para a China em 1695** (W 1354) e **chegou à China, noviço, em 1695** (JS 134,
378v). **Já não consta do catálogo de 1702**; em 1699 estudava Teologia moral. Goa 25, 364
dá-lhe outra naturalidade — Espinhel, 1677. A presença chinesa é a chegada (1695) e uma
estadia genérica «China» em 1702, sem lugar nomeado: daí a marca †.

**Fontes.** DEHERGNE, *Répertoire*, n.º 713, p. 267 — [doc 65, p. 267](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p267). Cotes: W [1354](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p65); Lus. 58 II; Goa 25, 364; JS 134, 378v, 383; Pf. [485](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p524)

### 98 · 1694 — José Simões
**`deh-jose-simoes`** · E. Coimbra **28-IV-1694** · n. Lamego 12-IV-1676 · † depois de 1751

Natural de Lamego, 12 de Abril de 1676 — ou de Coimbra, segundo outra indicação de
JS 134; «Lusitanus e monte Stellarum» (Serra da Estrela). Entrou em Coimbra a 28 de Abril
de 1694 (JS 134, 435). **Chegou à China a 12 de Outubro de 1705**; em **Lintsing em Junho
de 1707** e em **Pequim a 23 de Junho de 1707**; em **1713 em Nanchang (Nan-tch'ang fou,
Kiang-si)**; **procurador da vice-província em 1721**; **vice-provincial do Japão** quando
o provincial Pirès partiu para a Cochinchina (1724-1725). Em **1737, depois de 14 anos de
missão na China («ab anno 1704 ad annum 1715»)», estava no Seminário de Macau**; c. 1751 em
**Pequim** (Krahl, 67) e nesse ano eleito **procurador do Japão e da China em Portugal**
(JS 134, 438). Sacerdote em 1699, nas Índias (Goa 25, 373); professou em Kanchow a 31 de
Março de 1709 e de novo em Macau a 8 de Março de 1716. Filho de Sebastião Simões de
Carvalho e de Esperança Rebela.

**Fontes.** DEHERGNE, *Répertoire*, n.º 787, p. 291 — [doc 65, p. 291](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p291). Cotes: JS 134, 413v, 434, 435, 438; JS 175, 79; JS 25, 277v; Lus. 13, 130, 425; SF VI, 629; VII, 1233; Pf. [611](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p77)

### 99 · 1694 — Manuel de Sousa
**`deh-manuel-de-sousa`** · E. Lisboa **25-VIII-1694** · n. Lisboa 1677 · † Goa 18-VIII-1737

Natural de Lisboa, nascido em **1677**, entrou a **25 de Agosto de 1694**. Embarcou **noviço, não sacerdote, para o Japão, em 1701** (W 1450) e chegou a **Macau a 10 de Novembro de 1703**; em **1706** estava em **«Chinkiang» (Tchen-kiang) e em Hwaian fou, Kiang-nan**, e a **2 de Abril de 1707 foi exilado para Cantão**. Voltou, foi **exilado de novo para Cantão** e a **12 de Setembro de 1717** estava em **Macau**, passando depois a **Goa**. Sacerdote antes de **1706**, professou na igreja de S. José de «Foe xan», **Fatshan, a 31 de Julho de 1712**, e morreu em **Goa a 18 de Agosto de 1737**; o catálogo de Goa põe-no no **juvénato de Goa em 1697**, «alitur sumptibus suae provinciae (sinensis)», e não figura no catálogo do Japão de 1704.

**Fontes.** DEHERGNE, *Répertoire*, n.º 809, p. 297 — [doc 65, p. 297](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p297). Cotes: JS 171, 238; JS 134, 413v; W [1450](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p68); SF V, 529, 582; SF VI, 610; Lus. 24, 49; HS 53a, 41; Goa 27, 118v; JS 25, 254; Pf. [594](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p60)

### 100 · 1698 — João Mourão
**`deh-joao-mourao`** · E. Lisboa **22-I-1698** · n. Chaves 2-VIII-1681 · † Si-ning, Tartária 18-VIII-1726

Natural de Chaves, nasceu a **2 de Agosto de 1681** e entrou em **Lisboa a 22 de Janeiro de 1698**, embarcando em **1699** (W 1403). Chegou a **Macau em 1700** e estava em **Pequim em 1712**, de onde partiu para **Roma a 5 de Fevereiro de 1712**. Em **1721** estava em **Jehol** e a **30 de Julho de 1722 em Cantão**; voltou a **Pequim a 10 de Março de 1723** e a **5 de Abril de 1723** estava em **Si-ning, na Tartária**, onde morreu a **18 de Agosto de 1726**. A notícia conservada é apenas o seu remate bibliográfico: remete para D'Elu, *Il lontano confino e la tragica morte del P. João Mourão* (Lisboa, 1963), e cita Mgr Foucquet sobre «o estranho e funesto destino de um principal autor dos escândalos», que não assusta os seus confrades, defensores dos ritos.

**Fontes.** DEHERGNE, *Répertoire*, n.º 577, p. 221 — [doc 65, p. 221](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p221). Cotes: Pf. [559](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p598)

### 101 · 1699 — António de Melo
**`deh-antonio-de-melo`** · E. Coimbra **24-IV-1699** · n. Montemor-o-Velho (Coimbra) 3-VIII-1681 · † depois de 1752

Natural de Montemor-o-Velho (diocese de Coimbra), 3 de Agosto de 1681; **entrou em Coimbra
a 24 de Abril de 1699, para as missões** (Lus. 47, 16). Embarcou a 1 de Abril de 1715 no
*S. Francisco Xavier* (W 1589). Em **1723 no Tonquim, durante a perseguição** (JS 179,
249); em **1724 no Hainan**, onde presta juramento (AN: K 1375 n.º 77) e de onde escreve a
23 de Novembro (JS 179, 396), **sendo expulso em 1725**; depois no **Sião e no Tonquim**;
reclamado pela Propaganda (SOCP 1745, 108). Professou em Kẻ Sặt a 3 de Dezembro de 1719.
Morreu **depois de 1752** (JS 26, 47).

**Fontes.** DEHERGNE, *Répertoire*, n.º 539, p. 210 — [doc 65, p. 210](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p210). Cotes: W [1589](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p72); Lus. 47, [16](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1700-T1-LUS-47-8.html); 14, 93; JS 179, 249, 396; JS 26, 47; AN K 1375 n.º 77; SOCP 1745, 108; Pf. [657](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p123)

### 102 · 1702 — Miguel Vieira
**`deh-miguel-vieira`** · E. Lisboa **12-IX-1702** · n. Pedroso (diocese do Porto) 29-IX-1681 · † no mar, a caminho de Lisboa 17-V-1761

Irmão coadjutor natural de Pedroso, na diocese do Porto, nasceu a **29 de Setembro de 1681** e entrou em **Lisboa a 12 de Setembro de 1702** (13 de Setembro, diz Lus. 47, 82). Embarcou **para a China em 1706** (W 1492) e em **1707 foi mandado a Pequim**, onde foi **seis anos farmacêutico na Corte**; as enfermidades obrigaram-no a voltar a **Goa, como farmacêutico do hospital real**. Em **1725** era **procurador da vice-província da China nas Índias**, «região do Aquilão»; em **1740** estava em **Bombaim**, em **1741 e 1752** era de novo **procurador da vice-província em Goa** e em **1759** estava na residência «Veremiensi» (Verem, perto de Panjin ou Nova Goa), onde foi **preso em Outubro de 1760**. Professou «c. temp.» a **16 de Janeiro de 1717** (2 de Fevereiro, segundo Goa 26, 201) e morreu no exílio, **no mar, a três dias de Lisboa, a 17 de Maio de 1761**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 887, p. 330 — [doc 65, p. 330](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p330). Cotes: Goa 26, 201; JS 134, 436; Lus. 47, [82](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1705-T1-LUS-47-63.html); W 1492; Lus. 47, 178; SF V, 536; JS 134, 439; HS 53a, 113; Pf. [622](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p88); JS 134, 443v, 447.

### 103 · 1704 — Francisco Cordes
**`deh-francisco-de-cordes`** · E. Lisboa **21-IX-1704** · n. Lisboa 17-II-1689 · † Rufinella, Itália, depois de 1776 (?)

Natural de Lisboa, nasceu a **17 de Fevereiro de 1689** e entrou a **21 de Setembro de 1704**. Embarcou no *S. Ana* a **14 de Março de 1716** (W 1598) e chegou a **Macau a 3 de Agosto de 1716**; esteve em **Cantão em 1717 e 1721**, em **Fatshan em 1721** e no **exílio em Cantão em 1724**, passando a **Macau em 1732**. Em **1735** era **procurador da província do Japão** e com esse título estava em **Lisboa em 1751**; a **21 de Fevereiro de 1759 foi preso no forte de S. Julião** e a **6 de Setembro de 1767 deportado para a Itália**, vivendo em **Rufinella em 1775**. Professou em «Fo xan» = **Fatshan a 22 de Fevereiro de 1722** e terá morrido **depois de 1776, em Itália**; assina também «Francisco de Corde» (3 de Janeiro de 1734).

**Fontes.** DEHERGNE, *Répertoire*, n.º 193, p. 98 — [doc 65, p. 98](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p98). Cotes: Lus. 49, 35; RBS 397-8; JS 26, 47; Lus. 47, [86](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1705-T1-LUS-47-63.html); W [1598](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p73); JS 25, 287; Lus. 40b; Lus. 14, 196; Pf. [641](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p107)

### 104 · 1704 — Domingos Pinheiro
**`deh-domingos-pinheiro`** · E. Lisboa **9-XI-1704** · n. Loures (diocese de Lisboa) 21-III-1688 · † Pequim 16-VI-1748

Natural de Loures, na diocese de Lisboa, nasceu a **21 de Março de 1688** e entrou a **9 de Novembro de 1704**, sendo **Mestre em Artes**; foi **preceptor do Infante D. José, irmão do rei D. João V**. Embarcou **para a China em 1725** (W 1688), chegou a **26 de Agosto de 1726** e **acompanhou o embaixador D. Alexandre Metello de Sousa a Pequim**, onde era **matemático**. Foi **vice-provincial em 1732-1735 e 1741-1745** (os seus papéis estão na Biblioteca de Évora) e a **20 de Dezembro de 1739** foi nomeado pelo P. E. da Sylva Sintranus, que regressava à Europa, seu sucessor como **governador da diocese de Pequim**. Professou em **Lisboa a 2 de Fevereiro de 1722** e morreu em **Pequim a 16 de Junho de 1748**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 638, p. 242 — [doc 65, p. 242](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p242). Cotes: JS 199 I, 346-352; Lus. 47, 133; JS 134, 435; W [1688](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p75); Lus. 14, 189; Pf. [696](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p162)

### 105 · 1704 — Luís de Caldas
**`deh-luis-de-caldas`** · E. Coimbra **24-XII-1704** · n. Valadares (Braga) 20-XI-1689 · † ?

Natural de Valadares (diocese de Braga), 20 de Novembro de 1689; entrou a 24 de Dezembro de
1704 (Lus. 47, 133; Goa 26, 135v diz 24 de Dezembro de 1705). Embarcou a 12 de Abril de
1714 (W 1581). Em **1720 em Kanchow (Kiangsi)**, mas a **24 de Maio de 1721 chegou a
Cantão**, **chamado pelo visitador por ter entrado sem o *piao*** (JS 199 II, 513v); em
**1722 nas Índias**. Não consta do catálogo de Goa de 1725. Dehergne distingue-o de um
Aloísio Gonzaga Caldas (n. Lisboa 1736). A presença chinesa reduz-se a Kanchow (1720) e a
Cantão (1721): daí a marca † enquanto a data de morte é desconhecida.

**Fontes.** DEHERGNE, *Répertoire*, n.º 128, p. 79 — [doc 65, p. 79](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p79). Cotes: W [1581](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p72); Lus. 47, 133; Goa 26, 135v; JS 199 II, 513v; M 443, 677; AHU ms 1659, f. 22v; Pf. [664](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p130)

### 106 · 1704 — Manuel Pinto
**`deh-manuel-pinto-iii`** · E. Coimbra **30-XII-1704** · n. Nespereira (Viseu) 4-VIII-1690 · † Macau 11-VI-1743

Natural de Nespereira (diocese de Viseu), 4 de Agosto de 1690; entrou a 30 de Dezembro de
1704 (Lus. 47, 133). Embarcou a 14 de Março de 1716 no *S. Ana*, **directo a Macau**
(W 1600), que abordou a 31 de Agosto de 1716 (Pf. 643). **Missionário na China de 1719 a
1729** (JS 134, 434); em **Agosto de 1720 em Sungkiang (Song-kiang fou)**. A **23 de
Fevereiro de 1728 torna-se o primeiro superior da nova casa de S. José de Macau**, quando
os jesuítas da vice-província da China deixam o colégio de S. Paulo, da província do Japão,
por esta residência da vice-província; em **1737 no Seminário de Macau**. Professou a 15 de
Agosto de 1723 em «Sum kiam» (Sungkiang). Morreu em **Macau a 11 de Junho de 1743**. O
vice-provincial Mendes explica que Manuel Pinto entrou na China **com o *piao* e o nome
chinês de José Simões, Mou Jo-ché**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 647, p. 244 — [doc 65, p. 244](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p244). Cotes: W [1600](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p73); Lus. 47, 133; 14, 224; JS 134, 434, 435; JS 172, 25; AHU ms 1659, f. 114; Pf. [643](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p109), [663](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p129)

### 107 · 1707 — Francisco da Costa
**`deh-francisco-da-costa`** · E. Évora **9-II-1707** · n. Braga 22-IV-1691 · † Lisboa (Forte de S. Julião) 11-VIII-1766

Natural de Braga, nasceu a **22 de Abril de 1691** e entrou em **Évora a 9 de Fevereiro de 1707**. Embarcou a **12 de Abril de 1714** (W 1585) e chegou em **1717**, segundo M 443, mas o catálogo de 1717 declara «fuit in missione Cantoniensi, nunc in Cochinchina»; em **1751** estava em **Macau**. Foi **provincial do Japão de 1759 até à sua prisão, em Macau, a 5 de Julho de 1762**. Professou «Sinoae in regno Cocincinae» a **30 de Abril de 1724** e morreu a **11 de Agosto de 1766**, nas prisões do **forte de S. Julião, em Lisboa**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 210, p. 102 — [doc 65, p. 102](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p102). Cotes: Lus. 47, 133; W [1585](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p72); JS 25, 273; JS 25, 278; Lus. 14 II, 250; HS 53a, 132; Pf. [832](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p298)

### 108 · 1707 — Caetano Lopes
**`deh-caetano-lopes`** · E. Coimbra **17-II-1707** · n. Lisboa 2-VII-1690 · † Mangalore 17-V-1735

Natural de Lisboa, 2 de Julho de 1690; entrou a 17 de Fevereiro de 1707 (Lus. 47, 126).
Embarcou no *S. Ana*, **directo a Macau**, a 14 de Março de 1716 (W 1601), onde chegou a 31
de Agosto. Em **1717 e 1722 na missão de Cantão**; em **«Quey lin» (Kweilin, Kwangsi) em
1721**, onde **presta juramento em 1724** (AN: K 1375 n.º 77); **expulso para Macau em
1725**; em **1727 acompanha a Pequim o embaixador Metello de Souza, como intérprete**.
**Procurador da província do Japão**, escreve de Lisboa a 28 de Abril de 1730 («Macao veniens
Procurator in Urbem»); parte de novo para o Japão a 2 de Abril de 1734 (W 1809a). Era
**matemático**. Professou em Macau a 21 de Fevereiro de 1724. Morreu em **Mangalore a 17 de
Maio de 1735** (e não em Macau, Maio de 1736, como diz Pfister). Appiani chama-lhe «Siao Ly
lao-ye» (o pequeno senhor Ly).

**Fontes.** DEHERGNE, *Répertoire*, n.º 486, p. 193 — [doc 65, p. 193](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p193). Cotes: W [1601](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p73), 1809a; Lus. 47, 126; 14, 247; JS 25, 273, 278; JS 179, 388; JS 180, 143; JS 194 II, 259; JS 25, 287; BN: O2 n.º 441; Streit VII, n.º 3917; Pf. [652](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p118)

### 109 · 1709 — Luís de Sequeira
**`deh-luis-de-sequeira`** · E. Lisboa **1-IX-1709** · n. Carcavelos 4-XII-1693 · † Thalassery 12-II-1763

Natural de Carcavelos, nasceu a **4 de Dezembro de 1693**, era **Mestre em Artes** e entrou a **1 de Setembro de 1709** (e não a 7, como diz JS 134, 440). Embarcou **para a China em 1725** (W 1690) e chegou a **26 de Agosto de 1726**; em **1729** estava no **Hou-kouang** e em **1743 em Macau, como reitor do Colégio**. Foi **vice-provincial da China de 1745 a Janeiro de 1749, em Macau**, e de novo em **1751-1752**; **preso em Macau a 5 de Julho de 1762**, embarcou a **5 de Novembro** para as prisões de Lisboa. Professou a **2 de Fevereiro de 1727** e morreu «in mari» a **12 de Fevereiro de 1763**, no porto de **Talicheri, na costa do Malabar** (Tellicherry, perto de Mahé); M 443 chama-lhe Joseph de Sigueyra.

**Fontes.** DEHERGNE, *Répertoire*, n.º 761, p. 284 — [doc 65, p. 284](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p284). Cotes: JS 134, 435, 438, 440, 446; Lus. 47, [196v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1717-T1-LUS-47-185.html); W [1690](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p75); HS 53a, 130; Pf. [698](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p164)

### 110 · 1709 — Paulo de Mesquita
**`deh-paulo-de-mesquita`** · E. Lisboa **8-IX-1709** · n. Basto (diocese de Braga) 13-II-1692 · † Pequim 5-III-1729

Natural de Basto, na diocese de Braga, nasceu a **13 de Fevereiro de 1692** e entrou em **Lisboa a 8 de Setembro de 1709** (Lus. 47, 143, onde se lê «Misquita»). Embarcou em **1725** (W 1687) e chegou a **26 de Agosto de 1726**, estando em **Pequim a 19 de Novembro de 1726**, como **matemático**; fora ordenado sacerdote entre **1720 e 1725**. Professou em **Pequim a 2 de Fevereiro de 1727** e morreu em **Pequim a 5 de Março de 1729, com 36 anos**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 549, p. 213 — [doc 65, p. 213](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p213). Cotes: Lus. 47, 143; W [1687](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p75); JS 180, 230v; Lus. 14, 390; HS 50, 129v; HS 52, 221; Pf. [695](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p161)

### 111 · 1710 — Francisco Alberto
**`deh-francisco-alberto`** · E. Coimbra **1-III-1710** · n. Bragança 24-IV-1695 · † Azeitão 23-VI-1761

Natural de Bragança, 24 de Abril de 1695; entrou a 1 de Março de 1710 (JS 25, 281v).
Embarcou **não sacerdote** a 17 de Abril de 1717 (W 1621) e chegou a **Macau a 27 de Maio
de 1718**. **Missões na China de 1722 a 1732** (JS 134, 434): **Limchow (Lien-tcheou,
actual Hopu), no Kwangtung, em 1724**, e **Kweilin (Kouei-lin), no Kwangsi, em 1728**; em
**1734 ainda na China**. Em **1746 secretário da província do Japão** (Schütte, 299);
**procurador em Goa em 1751**. **Preso em 1759 e deportado para Portugal**. Professou a
15 de Agosto de 1728 em «Foxan» = **Fatshan** (Fo-chan-tchen), a sudeste de Cantão. Morreu
a **23 de Junho de 1761 em Azeitão**, no palácio dos duques de Aveiro convertido por
Pombal em prisão.

**Fontes.** DEHERGNE, *Répertoire*, n.º 12, p. 43 — [doc 65, p. 43](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p43). Cotes: W [1621](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p73); JS 25, 281v; JS 134, 434; Lus. 15, 4; JA 49-V-28 f. 327v; Schütte, 299; Pf. [657](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p123)

### 112 · 1712 — Agostinho de Barros †
**`deh-agostinho-de-barros`** · E. Coimbra **12-II-1712** · n. Arcos de Valdevez (Braga) 2-IX-1694 · † Cochinchina 19-II-1736

Natural de Arcos de Valdevez (diocese de Braga), 2 de Setembro de 1694; entrou a 12 de
Fevereiro de 1712 (Lus. 47, 306). **Embarcou para a China a 4 de Abril de 1730** (W 1752);
Lus. 48, 199 chama-lhe **«superior omnis missionis»** (da China); chegou em **1732**
(M 443, 678). Morreu a **19 de Fevereiro de 1736 na Cochinchina**, da província do Japão
(JS 53a, 16v). Desconhecido de Pfister. A presença chinesa é uma estadia genérica «China»
em 1732 — daí a marca †.

**Fontes.** DEHERGNE, *Répertoire*, n.º 80, p. 63 — [doc 65, p. 63](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p63). Cotes: W [1752](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p77); Lus. 47, 306; 48, 199; M 443, 678; JS 53a, 16v.

### 113 · 1712 — José de Sousa †
**`deh-jose-de-sousa`** · E. Coimbra **26-II-1712** · n. Murça (Braga) 1696 · † Cochinchina 13-IX-1733

Natural de **Murça** (diocese de Braga), 1696 — a naturalidade foi corrigida no projecto:
Dehergne escrevia «Múrcia, d. de Braga», e o registo dos entrantes da província (BNP,
Pombalina 231, ano 1712, n.º 532, ed. de 1911, p. 16) diz «José de Souza | Murça (Braga) |
… | Coimbra | 26 fev. | Schol.». **Entrou no Noviciado de Coimbra a 26 de Fevereiro de
1712** (confiança alta). **Chegou à China em 1726** (M 443, 677); professou os 4 votos em
Macau a 18 de Janeiro de 1733 e **morreu a 13 de Setembro de 1733 na Cochinchina**, embora
marcado da vice-província da China (HS 52, 144; 53a, 6). A presença chinesa é um único
registo, «China, 1726», sem lugar nomeado: daí a marca †.

**Fontes.** DEHERGNE, *Répertoire*, n.º 808, p. 296 — [doc 65, p. 296](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p296). Cotes: M 443, 677; Lus. 15, 146; Lus. 47, [192](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1717-T1-LUS-47-185.html); HS 52, 144; 53a, 6; BNP Pombalina 231, p. 16, n.º 532. · Ficha do lugar de entrada: [`../portugal-no-entry/deh-jose-de-sousa.md`](../portugal-no-entry/deh-jose-de-sousa.md).

### 114 · 1712 — Policarpo de Sousa
**`deh-policarpo-de-sousa`** · E. Coimbra **31-X-1712** · n. Coimbra 26-I-1697 · † Pequim 26-V-1757

Natural de Coimbra, 26 de Janeiro de 1697; entrou a 31 de Outubro de 1712 (JS 134, 435).
**Embarcou para a China em 1725** (W 1689), **com a embaixada portuguesa de D. Alexandre
Metello**; **chegou em 1725 a Nanquim** e em **1726 foi chamado a Pequim como procurador**
(JS 180, 276v). A **17 de Dezembro de 1740 foi nomeado bispo de Pequim** (confirmado a
19 de Dezembro; breves de Bento XIV de 21-XII-1740 e 19-XII-1744), **sagrado em Macau a
3 de Novembro de 1743**. Professou em Pequim a 8 de Dezembro de 1732. Morreu em **Pequim a
26 de Maio de 1757**. A sua biblioteca está descrita no catálogo do Pé-t'ang de Verhaeren
(1949).

**Fontes.** DEHERGNE, *Répertoire*, n.º 811, p. 297 — [doc 65, p. 297](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p297). Cotes: W [1689](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p75); JS 134, 435; JS 180, 276v; Lus. 15, 120; Lus. 47, [191v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1717-T1-LUS-47-185.html); M 306, 134; Streit VII, 3263, 3314; Pf. [701](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p167); Verhaeren, *Catalogue de la Bibliothèque du Pé-t'ang* (1949). · Ficha do lugar de entrada: [`../portugal-no-entry/deh-policarpo-de-sousa.md`](../portugal-no-entry/deh-policarpo-de-sousa.md).

### 115 · 1720 — Martim Correa
**`deh-martim-correa`** · E. Lisboa **15-VIII-1720** · n. Lisboa 11-XI-1699 · † Sungkiang fou, Kiangnan 1786

Natural de Lisboa, nasceu a **11 de Novembro de 1699** e entrou a **15 de Agosto de 1720**; é também chamado **Martinho**. Embarcou em **1725** (W 1691) e chegou à **China em 1726**; no **Kiangnan** esteve em **«Cham-xo, Songkiang, Chang-hai»** e depois em **«Ou-si», Wusih**, e em **1785 era o único missionário do Kiang-nan**. Professou como **coadjutor espiritual** a **3 de Agosto de 1732**, «Sum kiam, in domo privata cujusdam Xmi» (em casa particular de um cristão). Morreu no **Sungkiang fou, no Kiangnan, em 1786**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 197, p. 99 — [doc 65, p. 99](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p99). Cotes: JS 134, 435v; W [1691](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p75); Lus. 24, 133; Pf. [703](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p169)

### 116 · 1723 — Manuel de Aguiar
**`deh-manuel-de-aguiar`** · E. Évora **1723** · n. Setúbal 1-XI-1704 · † Urbino (Itália) 8-I-1773

Natural de **Setúbal**, 1 de Novembro de 1704; entrou em **Évora em 1723** (Goa 26, 209) — e
não em 1740, como diz JS 134, 446. Embarcou **para Goa** a **4-IV-1730** (W 1736) e estava
**na China em 1743** (JS 134, 446). Sacerdote em 1732; os seus votos, professados em
**Nanfeng (Kiangsi) a 23-V-1754** (Lus. 17, 147), revelam o lugar da sua missão.
**Preso em Macau a 5-VII-1762** e no **forte de S. Julião de 19-X-1764 a 9-VII-1767**
(ou 6-IX-1767, segundo Lus. 41, 100); deportado, morreu em **Urbino, Itália, a 8-I-1773**
— se não se confundir com o homónimo n. Carraredo (Braga) a 17-I-1729.

**Fontes.** DEHERGNE, *Répertoire*, n.º 7, p. 42 — [doc 65, p. 42](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p42). Cotes: W [1736](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p77); Goa 26, 209; JS 134, 446; Lus. 17, 147; Lus. 41, [100](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1768-T1-China-LUS-41-97.html); Pf. [808](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p274)

### 117 · 1724 — João de Barros †
**`deh-joao-de-barros`** · E. Lisboa **2-IV-1724** · n. Gradil (Lisboa) 22-I-1708 · † Goa 6-III-1736

Natural do **Gradil** (diocese de Lisboa), 22 de Janeiro de 1708; entrou em **Lisboa a
2-IV-1724** (Lus. 47, 309). **Embarcou não sacerdote para a China a 4-IV-1730**, ao mesmo
tempo que o P. Agostinho de Barros (W 1753; Lus. 48, 199). Era **sacerdote da vice-província
da China em 1734** (Goa 26, 235), mas em **1735 estava em Goa** (Goa 27, 165v), onde
**morreu a 6-III-1736**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 83, p. 64 — [doc 65, p. 64](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p64). Cotes: Lus. 47, 309; W [1753](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p77); Lus. 48, 199; Goa 26, 235; Goa 27, 165v; HS 53a, 16.

### 118 · 1724 — Manuel de Carvalho †
**`deh-manuel-de-carvalho`** · E. Coimbra **2-IV-1724** · n. Porto de Mós (Leiria) 14-I-1710 · † Urbania (Itália) 23-III-1787

Natural de Porto de Mós (diocese de Leiria; outros dizem de Lisboa), 14 de Janeiro de 1710;
entrou a 2 de Abril de 1724 (Lus. 47, 309; 48, 20v). **Embarcou para o Japão em 1732**
(W 1800) e foi **missionário no Tonquim de 1736 a 1750**; depois **passa à China** (Lus. 49,
59 n.º 844; Lus. 49, f. 79, 94v, 109v). **Capturado em Macau a 5 de Julho de 1762**,
**preso no forte de S. Julião a 19 de Outubro de 1764** e **deportado para a Itália a 9 de
Julho de 1767**; estaria em 1775 em Rifinella e é, sem dúvida, o mesmo que morre a 23 de
Março de 1787 em **Urbania, Itália** (Lus. 40, 79v). Professou em Làngòi (Tonquim) a 12 de
Novembro de 1741 (c. spir.). A passagem à China não tem lugar nomeado — daí a marca †.

**Fontes.** DEHERGNE, *Répertoire*, n.º 150, p. 85 — [doc 65, p. 85](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p85). Cotes: W [1800](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p79); Lus. 47, 309; 48, 20v; 49, 59 n.º 844, f. 79, 94v, 109v; 24, 206; Lus. 40, 79v; Pf. [981](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p447)

### 119 · 1725 — António Gomes
**`deh-antonio-gomes`** · E. Coimbra **28-V-1725** · n. Quintela da Lapa 1706 · † Pequim 20-IV-1751

Natural de Quintela da Lapa, 1706; entrou em Coimbra a 28 de Maio de 1725 (Goa 26, 209v).
**Embarcou em Goa em 1727, sendo noviço** (W 1709), e foi missionário em **Diu e Salsete**.
**Chegou à China em 1742** (M 443, 678); em **1744 em Pequim, como cirurgião**; em **1746
missionário no Kiangnan** (M 444, 238); **vice-provincial da China em 1748-1751**. Sacerdote
c. 1733, professou em Goa a 8 de Setembro de 1742. Morreu a **20 de Abril de 1751 em
Pequim**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 370, p. 150 — [doc 65, p. 150](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p150). Cotes: W [1709](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p76); Goa 26, 209v; M 443, 678; M 444, 238; Lus. 16, 47; HS 53a, 72; Planchet, 196; Pf. [812](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p278)

### 120 · 1728 — Félix da Rocha
**`deh-felix-da-rocha`** · E. Lisboa **1-V-1728** · n. Lisboa 31-VIII-1713 · † Pequim 22-V-1781

Natural de **Lisboa**, 31 de Agosto de 1713 (a base regista 1716 — divergência a rever);
entrou em **Lisboa a 1-V-1728** (Lus. 48, 44). **Embarcou não sacerdote para a China a
13-IV-1735** (W 1824; Lus. 48, 200) e chegou em **1737 ao Seminário de Macau** (JS 134,
434); **nomeado astrónomo da Corte a 12-I-1738**, chegou a **Pequim a 1-V**. Em **1753
assessor do Tribunal das Matemáticas e mandarim de 6.ª classe**, mais tarde de 3.ª;
**vice-provincial da China (1753-1759)**; levantou as **cartas da Dzoungária** (eleutas),
partindo de Pequim a 21-III-1756, e do **Pequeno Tibete («Kinchuen»), 1774 e 1777**;
**presidente do Tribunal das Matemáticas em 1774**; entregou o M.E.P. Gleyo no **Szechwan**.
Sacerdote antes de 1737, em Macau; professou em Pequim a 2-II-1747. Morreu em **Pequim a
22-V-1781**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 692, p. 261 — [doc 65, p. 261](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p261). Cotes: W [1824](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p80); Lus. 48, 44, 200; 16, 265; JS 134, 434, 435; SOCP t. 50 (1755) f. 278; t. 51 (1757) f. 528; Pf. [773](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p239); Rodrigues, *Jesuítas Portugueses Astrónomos*, 58-65, 119-125.

### 121 · 1729 — Manuel Viegas
**`deh-manuel-viegas`** · E. Évora **31-VII-1729** (Mestre em Artes) · n. Marvão (Portalegre) 2-VII-1713 · † depois de 1768

Natural de **Marvão** (diocese de Portalegre), 2 de Julho de 1713; entrou em **Évora a
31-VII-1729**, sendo Mestre em Artes (JS 134, 440). **Embarcou não sacerdote em 1746**
(W 1911); **procurador da vice-província da China em Goa**, diz-se em 1751 (JS 134, 438), e
**chegou em 1752 ao Kiangnan** (JS 134, 442, 446), onde foi **superior da missão**.
**Preso em Maio de 1754**, **exilado para Macau, onde chegou a 1-IV-1756** (SOCP 1757-1760,
f. 525-528); em **1761 em Macau** (JS 98, 74) e em **1768 nas Filipinas** (Cushner, 68).
Professou a 15-VIII-1746 ou 2-II-1747. Morreu **depois de 1768**, data do último catálogo
das Filipinas. O catálogo de 1717 dizê-lo n. S. Marcos (Évora), E. 9-V-1717 (Lus. 47, 198),
o que o catálogo de 1734 ignora.

**Fontes.** DEHERGNE, *Répertoire*, n.º 885, p. 329 — [doc 65, p. 329](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p329). Cotes: W 1911; Lus. 16 II, 219; Lus. 47, [198](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1717-T1-LUS-47-185.html); JS 134, 434, 438, 440, 442, 446; JS 98, 74; SOCP 1757-1760, f. 525-528; Pf. [869](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p335)

### 122 · 1732 — João de Loureiro
**`deh-joao-de-loureiro`** · E. Lisboa **3-V-1732** · n. Lisboa 8-IX-1717 · † Lisboa 18-X-1791

Natural de **Lisboa**, 8 de Setembro de 1717 (Lus. 48, 90; JS 25, 287 diz 28-VIII); entrou
em **Lisboa a 3-V-1732**. **Embarcou para o Japão a 13-IV-1735** (W 1828); em **Goa (1735 e
1738)** e em **Macau (1738 e 1742)**; passou à **Cochinchina em 1742**, em **Hué (1752 e
1777)**, e foi **superior da missão em 1753**; em **Cantão em 1778 e 1781, como procurador**,
regressando a **Lisboa em Março de 1781**. Morreu em **Lisboa (Sta. Engrácia) a 18-X-1791**.
É o autor da *Flora Cochinchinensis*, que estuda cerca de 697 espécies da Cochinchina —
**254 só da China** e 292 comuns aos dois países.

**Fontes.** DEHERGNE, *Répertoire*, n.º 496, p. 195 — [doc 65, p. 195](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p195). Cotes: W [1828](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p80); Lus. 48, 90; JS 25, 287; Pf. [980](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p446); Braga, BEM (1938), 618-634; Streit VI, 1817; XI, 35, 657.

### 123 · 1736 — Bartolomeu de Azevedo
**`deh-bartolomeu-de-azevedo`** · E. Lisboa **22-III-1736** · n. Viana do Castelo 24-VIII-1718 · † Pequim 29-X-1755

Natural de **Viana** (diocese de Braga), 24 de Agosto de 1718; entrou em **Lisboa a
22-III-1736** (Lus. 48, 267). Sacerdote c. 1744 (estava em Teologia em 1743); **embarcou
c. 1745** (W 1907). Morreu a **29-X-1755**, segundo a lápide (Planchet, 193), na **região de
Pequim**; Pfister (829) fazê-lo morrer a 29-X-1745, um decénio antes.

**Fontes.** DEHERGNE, *Répertoire*, n.º 56, p. 57 — [doc 65, p. 57](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p57). Cotes: W 1907; Lus. 48, 267; Planchet, 193; Pf. [829](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p295)

### 124 · 1736 — António Pires
**`deh-antonio-pires`** · E. Lisboa **24-III-1736** · n. Lisboa 1-V-1721 · † 1759

Natural de **Lisboa**, 1 de Maio de 1721; **entrou em Lisboa a 24-III-1736, para as
missões** (Lus. 48, 167v; JS 134, 442v diz 31-X-1736). **Embarcou não sacerdote em 1746**
(W 1913) e chegou em **1746** (M 443, 679: «Piras»); em **1751 no Kiang-nan** (Lus. 48, 274).
**Preso em Maio de 1754** (Krahl, 113) e **exilado dois anos depois**. Sacerdote c. 1745;
professou em «Macai» (Macau) a **3-V-1756** (Lus. 17, 215). Morreu em **1759**, «nescitur
dies et mensis» (HS 53a, 114).

**Fontes.** DEHERGNE, *Répertoire*, n.º 649, p. 244 — [doc 65, p. 244](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p244). Cotes: W 1913; Lus. 48, 167v, 274; 17, 215; JS 134, 440v, 442v; HS 53a, 114; Krahl, 113; Pf. [867](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p333)

### 125 · 1736 — Manuel da Motta †
**`deh-manuel-da-motta`** · E. Coimbra **19-V-1736** (Mestre em Artes) · n. Braga 20-VII-1720 · † Hou-nan 1782

Natural de Braga, 20 de Julho de 1720 (Lus. 48, 149), Mestre em Artes; entrou a 19 de Maio
de 1736 (Lus. 48, 214). **Embarcou não sacerdote para a China em 1748** (W 1941) — o seu
nome aparece riscado nos catálogos de Lus. 48, 214 e 361 para 1748. Em **1754 na China
central**; em **1757 no Hou-nan** (SOCP 55, 1765, 355); em **1765 tem 82 cristandades
dispersas pelo Hou-kouang**, «plerumque» pouco numerosas. Professou a 13 de Dezembro de
1767 («Emanuel da Motta, U cham fu, Hu Kuam», Hisp. 34, 476). Morreu em **1782, no
Hou-nan**. Não confundir com o P. Manuel da Matta (n.º 529).

**Fontes.** DEHERGNE, *Répertoire*, n.º 575, p. 221 — [doc 65, p. 221](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p221). Cotes: W 1941; Lus. 48, 149, 214, 361; SOCP 55 (1765), 355; Hisp. 34, 476; Pf. [835](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p301)

### 126 · 1738 — Dionísio Ferreira
**`deh-dionisio-ferreira`** · E. Lisboa **5-II-1738** · n. Lisboa 9/10-X-1720 · † Castel Gandolfo 22-III-1771

Natural de **Lisboa**, 9 ou 10 de Outubro de 1720 (9, JS 134, 440v; 10, Lus. 41, 100);
entrou a **5-II-1738**. **Embarcou em 1745** (W 1908: «Dinis Ferreira») e **chegou em 1745**
(JS 134, 446; e não 1746, como diz JS 134, 439). Em **1745 residia em «Ko-li-tsem» do
Kiating, no Kiangnan** (M 435, 362), onde foi **capturado a 8-XII-1753** (M 445, 245-248);
**exilado em Macau em 1756**, aí **preso a 5-VII-1762** e no **forte de S. Julião de
19-X-1764 a 6-IX-1767**, antes da deportação para Itália. Professou em Macau a **3-V-1756**
(Lus. 17, 222). Morreu em **Castel Gandolfo a 22-III-1771**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 300, p. 129 — [doc 65, p. 129](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p129). Cotes: W 1908; Lus. 17, 222; Lus. 41, [100](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1768-T1-China-LUS-41-97.html), [193](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1768-T8-Defuncti-LUS-41-179.html); JS 134, 439, 440v, 446; M 435, 362; M 445, 245-248; HS 53a, 153; Pf. [830](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p296)

### 127 · 1739 — José de Espinha
**`deh-jose-de-espinha`** · E. Lisboa (Arroios) **4-VI-1739** (Mestre em Artes) · n. Vilar Torpim (Lamego) 22-XII-1722 · † Pequim 10-VII-1788

Natural de **Vilar Torpim** (diocese de Lamego), 22 de Dezembro de 1722; **entrou em Arroios
a 4-VI-1739**, sendo Mestre em Artes (Lus. 48, 267). **Embarcou em 1749 «para Goa»**
(W 1942); em **1751 em Macau** e a **22-VIII em Pequim**. **Mandarim de 4.ª classe**, vai
**levantar a carta dos torgutes a 21-III-1756** (AN: Marine 2 JJ 69); **vice-provincial da
China (1762-1765)** e de novo no tempo da **supressão em 1775**; em **1770 vice-presidente e
em 1781 presidente do Tribunal das Matemáticas**; nomeado **vigário geral do bispo de Macau
sobre a diocese de Pequim** (contra D. João de Laimbeckhoven, administrador legítimo da sé
de Pequim havia 19 anos, a quem a Propaganda deu razão) e, por sua vez, **administrador da
sé vacante de Pequim a 20-IV-1782**. Sacerdote c. 1749; professou «in urbe Hami (Tartária
sinense-ocidental)» a **28-XI-1756**. Morreu em **Pequim a 10-VII-1788**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 277, p. 121 — [doc 65, p. 121](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p121). Cotes: W 1942; Lus. 48, 267; 17, 249; JS 134, 440v, 443; AN Marine 2 JJ 69; SOCP Miscell. Cina t. 1, f. 583-589; Planchet, 151; Streit VII, 3608, 3636; Pf. [865](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p331); Mensaert (1951), 326-346.

### 128 · 1742 — Inácio Pires
**`deh-inacio-pires`** · E. Coimbra **27-IV-1742** · n. Meãs do Campo (Coimbra) 4-VII-1724 · † depois de 1776

Natural de Meãs do Campo (diocese de Coimbra), 4 de Julho de 1724; entrou em Coimbra a
27 de Abril de 1742. **Embarcou para a China em 1750** (W 1989) e **chegou em 1753**
(JS 134, 446); em **1755 no Fukien**, depois no **Kiang-nan**; **preso em Song-kiang fou a
23 de Outubro de 1765** (Krahl, 117). Sacerdote entre 1743 e 1750; professou «in pago Inxam
civitatis Nancham» (Kiangsi) a 2 de Março de 1760. Morreu **depois de 1776** (Krahl, 220).

**Fontes.** DEHERGNE, *Répertoire*, n.º 651, p. 245 — [doc 65, p. 245](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p245). Cotes: W [1989](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p85); Lus. 49, 57v; 17, 356; JS 134, 446; Krahl, 117, 220; Pf. [870](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p336)

---

### 129 · 1745 — André Rodrigues
**`deh-andre-rodrigues`** · E. Lisboa **23-IV-1745** · n. Mortágua (Coimbra) 2-II-1729 · † Pequim 2-XII-1796

Natural de **Mortágua** (diocese de Coimbra), 2 de Fevereiro de 1729 (Lus. 49, 59 diz 3 de
Fevereiro); Mestre em Artes; **entrou a 23-IV-1745 em Arroios, destinado à China**.
**Embarcou em Lisboa para a China em 1754** (W 2071; Lus. 49, 206v) e **chegou a Pequim a
13-V-1759, como astrónomo**. Em **1775 vice-presidente e depois presidente do Tribunal das
Matemáticas**; **mestre dos noviços chineses em 1767**. Sacerdote entre 1749 e 1754;
professou em Pequim, na igreja oriental (Tong-t'ang), a **2-II-1767**. **Mandarim de
3.ª ordem a 19-VIII-1793**, como intérprete na embaixada inglesa (LSF, 326). Morreu em
**Pequim a 2-XII-1796**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 698, p. 263 — [doc 65, p. 263](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p263). Cotes: W [2071](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p87); Lus. 49, 59, 206v; 17a, 111; JS 134, 443, 446; LSF, 326; Pf. [888](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p354); Rodrigues, *Jesuítas Portugueses Astrónomos*.

### 130 · 1746 — José Bernardo de Almeida
**`deh-jose-bernardo-de-almeida`** · E. Lisboa **23-II-1746** · n. Penela (Coimbra) 18-IX-1728 · † Pequim 12-XI-1805

Natural de **Penela** (diocese de Coimbra), 18 de Setembro de 1728 (Lus. 49, 58; Planchet
diz 15-I-1728); **entrou a 23-II-1746 em Arroios**. **Embarcou entre 1755 e 1758 não
sacerdote** (W 2099, que o chama «João Bernardo de Almeida») e **chegou a 13-V-1759**
(Lus. 49, 139); em **Pequim em 1759**. **Presidente do Tribunal das Matemáticas em Pequim
de 1779(?) a 1793**, mas também **médico e farmacêutico**. A fórmula dos votos não foi
encontrada. Morreu em **Pequim a 12-XI-1805**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 23, p. 47 — [doc 65, p. 47](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p47). Cotes: W 2099; Lus. 49, 58, 129, 139; Planchet, 154; Pf. [886](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p352); Rodrigues, *Jesuítas Portugueses Astrónomos* (1925).

### 131 · 1746 — Manuel de Matos
**`deh-manuel-de-matos`** · E. Évora **5-IV-1746** · n. Viseu 10-V-1725 · † Pequim 22-XI-1764

Natural de **Viseu**, 10 de Maio de 1725; **entrou para as missões em Évora a 5-IV-1746**
(Lus. 48, 360v; JS 134, 439v; JS 134, 443v diz por erro 5-IV-1749). **Embarcou em 1749**
(W 1956) e **chegou a Pequim a 22-VIII-1751, como cirurgião e farmacêutico**. Irmão
coadjutor. Morreu em **Pequim a 22-XI-1764**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 532, p. 208 — [doc 65, p. 208](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p208). Cotes: W 1956; Lus. 48, 360v; JS 134, 439v, 443v; Planchet, 191; Pf. [868](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p334)

---

## Apêndice A — os entrados em Portugal só com Macau (43)

Presença documentada em Macau (porto, colégio, seminário, procuradoria), sem lugar no continente.
Ordenados pela entrada.

| Nome | E. | Macau (datas) | Função na missão | Morte | Notícia |
|---|---|---|---|---|---|
| Gonçalo Álvares (`deh-goncalo-alvares`) | Coimbra 1549 | 1572 | Visitador das Índias e do Japão | [A caminho do Japão] VII-1573 | [p. 48](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p48) |
| João Rodrigues de Sainan (`deh-joao-rodrigues-de-sainan`) | Coimbra 1555 | 1616 | — | — ? | [p. 264](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p264) |
| Pedro Martins (`deh-pedro-martins`) | Coimbra 1556 | VIII-1593–III-1597 | — | [No mar, a caminho de Malaca] 13-II-1598 | [p. 206](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p206) |
| Lourenço Mexia (`deh-lourenco-mexia`) | Coimbra 1560 | 7-VII-1579–1588 | Superior da residência de Macau; Analista das missões da China e do Japão | Macau 1599 | [p. 214](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p214) |
| Luís Cerqueira (`deh-luis-cerqueira`) | Évora 1566 | 1595 | — | Nagasaki 15-II-1614 | [p. 89](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p89) |
| António Rodrigues (`deh-antonio-rodrigues`) | Évora 1571 | 14-I-1600–I-1603 | Consultor da missão de Macau | ? 1633 | [p. 263](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p263) |
| Diogo Antunes (`deh-diogo-antunes`) | Évora 1571 | 1587 | — | Japão VII-1610 | [p. 53](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p53) |
| Francisco Vieira (`deh-francisco-vieira`) | Coimbra 1574 | V-1616–5-XI-1619 | Visitador do Japão e da China | Macau (colégio) 21-XII-1619 | [p. 329](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p329) |
| Manuel Gaspar (`deh-manuel-gaspar`) | Coimbra 1575 | 15-I-1603–10-II-1611 | Procurador da China e do Japão | — ? | [p. 144](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p144) |
| Valentim de Carvalho (`deh-valentim-de-carvalho`) | Évora 1576 | 1596–15-I-1615 | Reitor do Colégio de Macau; Provincial do Japão | Goa XII-1630 | [p. 85](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p85) |
| João Rodrigues Girão (`deh-joao-rodrigues-girao`) | Coimbra 1576 | 1614–1627 | — | Macau 15-X-1629 | [p. 265](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p265) |
| Diogo Correia Valente (`deh-diogo-correia-valente`) | Coimbra 1584 | XI-1619 | — | Macau 28-X-1633 | [p. 98](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p98) |
| Jerónimo Rodrigues, sénior (`deh-jeronimo-rodrigues-senior`) | Coimbra 1585 | — | Vice-provincial do Japão; Visitador do Japão e da China | Macau 5-VII-1628 | [p. 264](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p264) |
| Francisco Pacheco (`deh-francisco-pacheco`) | Coimbra 1586 | XI-1614 | Reitor do Colégio de Macau; Provincial do Japão | Nagasaki 20-VI-1626 | [p. 229](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p229) |
| Manuel de Azevedo (`deh-manuel-de-azevedo`) | Lisboa 1587 | — | Visitador do Japão e da China | Macau 3-II-1650 | [p. 58](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p58) |
| Gabriel de Matos (`deh-gabriel-de-matos`) | Évora 1588 | 5-I-1615–1628 | Reitor do Colégio de Macau; Visitador do Japão e da China | Macau 9-I-1634 | [p. 208](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p208) |
| Sebastião Vieira (`deh-sebastiao-vieira`) | Coimbra 1591 | 1604–II-1624 | Secretário da Congregação Provincial do Japão; Vice-provincial do Japão | Edo 6-VI-1634 | [p. 330](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p330) |
| Gaspar Luís (`deh-gaspar-luis`) | Évora 1602 | IX-1620–1638 | Reitor do Colégio de Macau; Vice-provincial do Japão | ? 1648 | [p. 197](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p197) |
| Gaspar do Amaral (`deh-gaspar-do-amaral`) | Coimbra 1608 | 1640–1645 | Vice-provincial do Japão | [Perto de Hainan] 26-II-1646 | [p. 49](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p49) |
| Manuel de Figueiredo (`deh-manuel-de-figueiredo`) | Évora 1611 | 1622 | Procurador da Vice-província da China | Macau 8-XI-1663 | [p. 131](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p131) |
| Sebastião da Maia (`deh-sebastiao-da-maia`) | Coimbra 1611 | — | Provincial do Japão; Visitador do Japão e da China | Macau 16-VI-1664 | [p. 201](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p201) |
| João Cabral (`deh-joao-cabral`) | Coimbra 1615 | 2-XI-1647–1652 | Vice-Provincial do Japão; Reitor do colégio de Macau | Goa 4-VII-1669 | [p. 79](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p79) |
| Luís da Gama (`deh-luis-da-gama`) | Lisboa 1625 | 23-VII-1670 | Visitador do Japão e da China | Macau 5-VIII-1672 | [p. 143](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p143) |
| Lucas Correa (`deh-lucas-correa`) | Lisboa 1628 | 1648 | — | Chauli, província de Goa 10-VIII-1660 | [p. 99](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p99) |
| Manoel Soares (`deh-manoel-soares`) | Évora 1630 | — | — | Sião VII-1692 | [p. 294](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p294) |
| João Cardoso (`deh-joao-cardoso`) | Coimbra 1634 | 1669 | Provincial do Japão | [No mar, perto da Cochinchina] IX-1676 | [p. 82](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p82) |
| Gonçalo da Fonseca (`deh-goncalo-da-fonseca`) | Coimbra 1634 | 1657–1660 | Procurador da Vice-província da China | Macau 7-X-1662 | [p. 134](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p134) |
| Adriano Pestana (`deh-adriano-pestana`) | Coimbra 1635 | 1648–1654 | — | — ? | [p. 240](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p240) |
| Luís Pinheiro (`deh-luis-pinheiro`) | Coimbra 1637 | 2-XII-1654 | — | ? 1659 | [p. 242](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p242) |
| André Gomes (`deh-andre-gomes`) | Évora 1639 | 1665–1669 | Vice-provincial do Japão | Macau IX-1681 | [p. 150](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p150) |
| Tomé Vaz (`deh-tome-vaz`) | Évora 1646 | 1676 | Vice-reitor do Colégio de Macau; Reitor do Colégio de Macau | Macau 6-IX-1696 | [p. 323](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p323) |
| João de Abreu (`deh-joao-de-abreu`) | Évora 1648 | — | — | Macau 24-VI-1663 | [p. 41](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p41) |
| André Carneiro (`deh-andre-carneiro`) | Coimbra 1664 | 1696 | — | Goa 12-VI-1709 | [p. 83](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p83) |
| Domingos Álvares (`deh-domingos-alvares`) | Lisboa 1671 | — | — | Macau 13-XII-1683 | [p. 48](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p48) |
| Manuel de Sá (`deh-manuel-de-sa`) | Coimbra 1675 | 18-VII-1694–IV-1710 | — | Lisboa 22-IV-1728 | [p. 274](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p274) |
| Estanislau Machado (`deh-estanislau-machado`) | Coimbra 1681 | 1717–1718 | Provincial do Japão | Tonquim 20-VII-1729 | [p. 197](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p197) |
| António Freire (`deh-antonio-freire`) | Lisboa 1685 | 31-VIII-1716 | Superior da missão da Cochinchina; Visitador da missão da Cochinchina | Goa 2-III-1734 | [p. 140](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p140) |
| Félix-José Pereira (`deh-felix-jose-pereira`) | Lisboa 1690 | 31-VIII-1716 | Procurador do Japão | Tonquim 7-III-1723 | [p. 236](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p236) |
| Francisco Moreira (`deh-francisco-moreira`) | Coimbra 1704 | 31-VIII-1716 | — | Japão 25-IV-1739 | [p. 219](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p219) |
| Francisco de Lima (`deh-francisco-de-lima`) | Coimbra 1704 | 31-VIII-1716 | — | — ? | [p. 190](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p190) |
| Tomé Aranha (`deh-tome-aranha`) | Évora 1707 | 31-VIII-1716 | — | [No mar, a caminho da Cochinchina] 7-V-1717 | [p. 53](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p53) |
| José Montanha (`deh-jose-montanha-ii`) | Coimbra 1721 | 5-XI-1742–1748 | Provincial do Japão | Castel Gandolfo 10-X-1764 | [p. 216](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p216) |
| João de Lemos (`deh-joao-de-lemos`) | Coimbra 1726 | 1737 | — | — ? | [p. 187](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p187) |

**Nota sobre Manuel de Sá** (linha de 1675 no apêndice A): a única indicação continental é
um atributo `partida/Pequim/1694`; mas a notícia diz expressamente que, chegado a Macau a
18-VII-1694 como sócio do P. Spinola, **«empêché d'aller à Pékin, il retourne à Goa»**. Não
esteve, pois, em Pequim — fica no apêndice A, com Macau (1694 e 1710).

**Os 66 restantes.** Dos 240 entrados em Portugal, 66 não têm qualquer presença na China: ou
morreram na viagem, ou ficaram na Índia, no Japão ou na Europa. Não se listam aqui — a
listagem completa (com a razão de cada exclusão) está no livro irmão
[`portugal_china.xlsx`](portugal_china.xlsx), folha `excluded`, e nas fichas de
`../portugal-no-entry/` quando o caso é de lugar de entrada desconhecido.

---

## Apêndice B — outros missionários portugueses na China (50)

Portugueses com presença em China continental que **não entraram na Companhia em Portugal**.
Dividem-se em dois grupos: **B.1**, com o lugar de entrada desconhecido (34), e **B.2**, com o
lugar de entrada fora de Portugal (16: Goa 10, Macau 3, Japão 2, Índia 1).

### B.1 — lugar de entrada desconhecido (34)

Dehergne não indica a casa de entrada (`E. ?`); em muitos casos há data de entrada, o que
permite ordená-los. Biografias pela ordem da data de entrada.

### Bento de Matos
**`deh-bento-de-matos`** · E. ? **1615** · n. Vidigueira, diocese de Évora 1600 · † no mar, perto de Hainan 12-XII-1651

Natural de **Vidigueira** (diocese de Évora), **1600**; entrou na Companhia em **1615**, sem que a
notícia indique o lugar de entrada. Esteve na **Cochinchina** em **1627** e passou à **China** em
**Outubro de 1630** (**Foochow**, 1630-1635); em **1635** foi ao **Hainan**, que dividiu em secções, e
em **1640** e **1644** estava em **Macau**, em **1641** na **Cochinchina**. Professou em **Macau** a
**2 de Dezembro de 1641** e, segundo a notícia, morreu afogado pelos piratas perto do **Hainan** a
**12 de Dezembro de 1651**; Dehergne, porém, pensa que teria morrido entre **1657** e **1659**, pois
JA 49-IV-66, f. 56-60, o diz ainda prisioneiro em **1657**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 530, p. 208 — [doc 65, p. 208](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p208). Cotes: JS 134, 312; JS 25, 146v, 151, 160; Lus. 6, 36; HS 48; Pf. [208](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p247); JA 49-IV-66, f. 56-60.

### António Lopes, sénior
**`deh-antonio-lopes-senior`** · E. ? **1631** · n. Taveiro, diocese de Coimbra 1618 · † Macau 7-VI-1677

Natural de **Taveiro**, diocese de **Coimbra**, **1618**, entrou na Companhia em **1631**
(JS 25, 161). Foi **missionário no Hainan de 1660 a 1662**, estava no **colégio de Macau
em 1665**, sofreu **naufrágio em 1667** (JS 48, 103), encontrava-se em **Macau em 1669**
(JS 25, 36) e de novo no **Hainan em 1673**. Professou os votos em **Macau a 5 de Fevereiro
de 1657**, como coadjutor espiritual (Lus. 23, 14), e morreu em **Macau a 7 de Junho de
1677** (AHU ms 1659, f° 109). Dehergne nota que o catálogo de 1645 o omitiu e que só conhece
outro P. do mesmo nome, nascido em **1609** no Cartaxo, entrado em **1625** (Lus. 45, 22v
diz **1605**).

**Fontes.** DEHERGNE, *Répertoire*, n.º 484, p. 192 — [doc 65, p. 192](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p192). Cotes: JS 25, 36, 161; JS 48, 103; Lus. 23, 14; Lus. 44 II, [648](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1645-T1-LUS-44II-630.html); Lus. 45, [22v.](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1649-T1-LUS-45-C8.html)

### João Nunes
**`deh-joao-nunes`** · E. ? **1632** · n. Montemor 1613 · † entre 1655 e 1659

Natural de «Montemayore» (**Montemor**), **1613**, entrou na Companhia em **1632**
(JS 25, 146v). Embarcou **não sacerdote a 26 de Março de 1640** na *Nossa Senhora da
Atalaia* (W 895) e chegou ao **Hainan em 1647**, ano em que partiu para o **Tonquim a
1 de Novembro**; é dele a ânua do **Japão de 1655**, escrita em **Macau**
(JS 64, 312v-313v). Já não constava do catálogo de **1659** (JS 25, 169), pelo que morreu
entre **1655** e **1659**; Dehergne regista ainda um P. Johannes Nunius, mestre em Artes,
presente na consulta dos padres do Japão e da vice-província da China em **1645**
(JS 80, 38v), e dois homónimos (Lus. 44 II, 579, 589).

**Fontes.** DEHERGNE, *Répertoire*, n.º 590, p. 226 — [doc 65, p. 226](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p226). Cotes: JS 25, 146v, 169; JS 64, 312v-313v; JS 80, 38v; JS 126, 155-164; W [895](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p51); HS 48; Lus. 44 II, [579](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1639-T1-LUS-44II-570.html), [589](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1639-T1-LUS-44II-570.html); Pf. [332](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p371)

### Inácio Lobo
**`deh-inacio-lobo`** · E. ? **1624** (reentrou 1635) · n. Coimbra 1603 · † Índia (sem data)

Natural de **Coimbra**, **1603**, entrou na Companhia em **1624**, saiu e **reentrou em
1635** (JS 134, 312v). Embarcou **não sacerdote a 18 de Abril de 1630** (W 804) e chegou à
**China em 1633** (JS 134, 312v); a notícia situa-o em **Foochow por volta de 1631**
(JS 134, 309), em **Nanchang em 1634**, no **Fukien em 1635**, em **Shanghai por volta de
1638** e em **Cantão**. Foi sacerdote em **1631 ou 1632** (JS 134, 312v) e morreu nas
**Índias**, já fora da Companhia (Arch. S.J., Toledo, ms 042, n.º 14); o seu nome chinês
era Lou Na-tsio Liang-Kouei (Pf.).

**Fontes.** DEHERGNE, *Répertoire*, n.º 479, p. 191 — [doc 65, p. 191](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p191). Cotes: JS 134, 309, 312v; W [804](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p48); Pf. [208](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p247)

### Manuel Marques
**`deh-manuel-marques`** · E. ? **25-XI-1693** · n. diocese de Évora I-1674 · † ? antes de 1703

Natural da **diocese de Évora**, em **Janeiro de 1674**, entrou na Companhia a **25 de
Novembro de 1693** (JS 134, 399v). Embarcou **não sacerdote em 1696** (W 1364) e chegou em
**Março de 1699** (JS 134, 399v), destinado ao **Wuchang (Wou-tch'ang fou), no Hukwang**
(JS 134, 389) e, em **1701**, a **Pequim**, por ordem do rei de Portugal (SF VI, 1110). Era
sacerdote por volta de **1698**, pois em **1697**, em **Macau**, contava já quatro anos de
teologia (JS 134, 384). Já não constava do catálogo de **1703**, pelo que morreu antes desse
ano.

**Fontes.** DEHERGNE, *Répertoire*, n.º 516, p. 203 — [doc 65, p. 203](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p203). Cotes: JS 134, 384, 389, 399v; W [1364](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p65); SF VI, 1110; Pf. [537](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p576)

### Manuel Ribeiro, junior
**`deh-manuel-ribeiro-junior`** · E. ? **1-III-1700** · n. 28-II-1680 (naturalidade desconhecida) · † ? depois de 1753

Nascido a **28 de Fevereiro de 1680**, de naturalidade que a notícia não regista, entrou na
Companhia a **1 de Março de 1700** (JS 25, 279, 282) e embarcou **noviço e não sacerdote em
1701 para a China** (W 1447; Lus. 47, 115v). Foi **missionário em Cantão de 1717 a 1722**
(JS 25, 273v, 278) e em **1724** estava na **residência de Lei-tcheou fou** (JA 49-IV-66,
f° 117v); em **1751 e 1753** encontrava-se em **Macau** (JS 25, 287v, 289v). Professou como
**coadjutor espiritual a 13 de Julho de 1712** (JS 25, 276v) e morreu depois de **1753**; o
seu nome chinês era Lo.

**Fontes.** DEHERGNE, *Répertoire*, n.º 680, p. 255 — [doc 65, p. 255](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p255). Cotes: JS 25, 273v, 276v, 278, 279, 282, 287v, 289v; W [1447](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p68); Lus. 47, [115v](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1700-1705-T9-LUS-47-115.html); JA 49-IV-66, f° 117v.

### André Pereira
**`deh-andre-pereira`** · E. ? **17-VI-1707** · n. Porto 4-II-1689 · † Pequim 2-XII-1743

Natural do **Porto**, de pais ingleses, a **4 de Fevereiro de 1689** (ou **1690**, segundo
JS 134, 435), entrou na Companhia a **17 de Junho de 1707** (ou **18 de Julho**, JS 25, 278)
e foi **Mestre em Artes em Évora**. Embarcou a **14 de Março de 1716** num navio directo a
**Macau** (W 1606), onde chegou a **31 de Agosto**; esteve em **Cantão em 1716 e 1722**,
depois em **Macau** (SF V, 687) e em **Pequim a 5 de Setembro de 1724** (JS 134, 435 diz
**18 de Junho**). Em **1727** foi nomeado **assessor (vice-presidente) do P. Kogler no
Tribunal das Matemáticas**, tornou-se **mandarim**, foi **duas vezes vice-provincial**
(**1729-1732** e **1735-1741**) e membro da **Academia das Ciências de S. Petersburgo**
(**1736**); em **1741** privou com o astrónomo coreano An Kukpin. Professou no **Cantão a
18 de Junho de 1724** (Lus. 14 II, 244); o seu nome chinês era Siu Meou-Tö Tchouo-Hien, e
morreu em **Pequim a 2 de Dezembro de 1743** (Planchet, 179).

**Fontes.** DEHERGNE, *Répertoire*, n.º 615, p. 235 — [doc 65, p. 235](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p235). Cotes: JS 25, 273, 278, 279; JS 134, 435; W [1606](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p73); SF V, 687; Lus. 14 II, 244; Pf. [652](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p118)

### Inácio Francisco
**`deh-inacio-francisco`** · E. ? **24-VIII-1742** · n. Conraria, diocese de Coimbra 14-VIII-1725 · † Pequim 9-XII-1792

Natural de **Conraria**, diocese de **Coimbra**, a **14 de Agosto de 1725** (a lápide; ou
**21 de Agosto**), entrou para a missão da China a **24 de Agosto de 1742** (Lus. 49, 59).
**Cirurgião** e sacerdote por volta de **1750** (Lus. 49, 79), embarcou **para a China em
1752** (W 2021) e chegou nesse ano com o **embaixador português D. Francisco Xavier de Assis
Pacheco** (JS 134, 440, 446), indo ambos a **Pequim em 1753**. Professou como **coadjutor
espiritual a 4 de Novembro de 1767** em «in Tum cheu missionis Kim tum», que Dehergne situa
no **T'ong-tcheou do Hopei** (Lus. 24, 291). Morreu em **Pequim a 9 de Dezembro de 1792**
(Planchet, 198); o seu nome chinês era Tchang Chou Yi-na.

**Fontes.** DEHERGNE, *Répertoire*, n.º 334, p. 138 — [doc 65, p. 138](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p138). Cotes: Lus. 24, 291; Lus. 49, 59, 79; W [2021](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p86); JS 134, 440, 446; Pf. [869](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p335)

### João de Seixas
**`deh-joao-de-seixas`** · E. ? **25-XI-1727** · n. Lisboa 15-VIII-1710 · † Pequim 22-I-1785

Natural de **Lisboa**, **15 de Agosto de 1710** (JS 134, 438 e a inscrição tumular dizem
**1711**), entrou na Companhia a **25 de Novembro de 1727** (JS 134, 440; ou **1729**) e
embarcou em **1741** (W 1889). Chegou nesse ano à **Cochinchina** e passou à **China em
1742**, ano em que se encontrava no **Kiang-nan**, onde permaneceu até **1751**; professou,
como sacerdote, em **Shanghai a 8 de Dezembro de 1745** (Lus. 16, 202). Em **1753**
acompanhou o **embaixador português D. Pacheco** à Corte e ficou em **Pequim**, onde morreu a
**22 de Janeiro de 1785** (Planchet, 164); os seus nomes chineses eram Lin Tö-Yao Kié-Sieou e, mais
tarde, Wou. Dehergne regista ainda a reedição do seu *Tchao-yong chen-king* por Mons. Delaplace
(Pequim, 1878 e 1925) e adverte para homónimos (Lus. 48, 26v; Goa 26, 200; Pf. 805).

**Fontes.** DEHERGNE, *Répertoire*, n.º 754, p. 282 — [doc 65, p. 282](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p282). Cotes: JS 134, 438, 440; W [1889](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p82); Lus. 16, 202; Lus. 48, 26v; Goa 26, 200; Pf. [805](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p271)

### Manuel José
**`deh-manuel-jose`** · E. ? **20-VIII-1729** · n. Guimarães, diocese de Braga 26-VIII-1712

Natural de **Guimarães** («Guemara»), diocese de **Braga**, a **26 de Agosto de 1712**
(JS 134, 435v diz **15 de Agosto**, em Braga), entrou na Companhia a **20 de Agosto de 1729**
(Lus. 48, 45v; JS 134, 435v diz **2 de Agosto**). Embarcou **não sacerdote a 13 de Abril de
1735** (W 1825; Lus. 48, 200) e em **1737** estudava teologia no **seminário de Macau**
(JS 134, 434); chegou à missão em **1740**, ao **Hanchung (Han-tchong fou, Shansi)**
(SOCP 1746, 217), passando ao **Kiangnan em 1746-1748** e depois a **Macau**, onde deixaria
a Companhia. Fez o relato da **perseguição de 1754** no **Kiangnan** (M 445, 245-248,
271-272 e 319-360) e professou como sacerdote a **2 de Fevereiro de 1735** (Lus. 15, 205);
já não constava do catálogo de **1751** e desconhecem-se o lugar e a data da morte.

**Fontes.** DEHERGNE, *Répertoire*, n.º 422, p. 170 — [doc 65, p. 170](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p170). Cotes: Lus. 48, 45v, 200; Lus. 15, 205; JS 134, 434, 435v; W [1825](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p80); Pf. [794](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p260)

### Manuel Gomes Formão
**`deh-manuel-gomes-formao`** · E. ? **13-II-1734** · n. Melgaço, diocese de Braga **13-VII-1714** · † depois de 1776

Irmão coadjutor natural de **Melgaço** (diocese de Braga), entrou na Companhia a **13 de Fevereiro de 1734**. Em **1749** estava em **Lisboa** como **sócio do procurador da vice-província da China** e embarcou para a **China** entre **1755 e 1758** (W 2120), encontrando-se lá antes de **1763** (Lus. 49, 160v, n.º 498). Preso nas masmorras de **S. Julião** (Lisboa) a **11 de Maio de 1769**, foi **libertado em Março de 1777**; Dehergne escreve que morreu depois de **1776** (Pf. 982).

**Fontes.** DEHERGNE, *Répertoire*, n.º 372, p. 151 — [doc 65, p. 151](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p151). Cotes: Lus. 49, 35v, 160v; W 2120; Pf. [982](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p448)

### João Simões
**`deh-joao-simoes`** · E. ? **17-V-1734** · n. Penela, diocese de Coimbra **8-IX-1713** · † Itália, depois de 1773

Padre natural de **Penela** (diocese de Coimbra), entrou na Companhia a **17 de Maio de 1734** e embarcou em **1741** (W 1888), chegando em **1743** (JS 134, 438). Foi feito prisioneiro a **10 de Abril de 1746** e expulso para **Macau**, onde chegou a **2 de Julho de 1747** com ordem de regressar à Europa no navio seguinte; em **1748** terá estado em **Pequim** e em **1752** era **procurador da vice-província** em **Macau**. Em **1758** passou à província do **Brasil** (JS 98, 51), e em **1766** estava exilado em **Itália** (Lus. 41, 98); professou em **Pequim** a **15 de Agosto de 1751** (Lus. 17, 42) e, segundo Sommervogel, vivia ainda em **Sezze**, no Lácio, em **1773**, pelo que morreu depois desse ano (Pf. 809).

**Fontes.** DEHERGNE, *Répertoire*, n.º 786, p. 290 — [doc 65, p. 290](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p290). Cotes: Lus. 41, [98](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1768-T1-China-LUS-41-97.html); Lus. 17, 42; JS 134, 438, 440; JS 98, 51; W [1888](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p82); Pf. [809](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p275)

### Domingos da Silva
**`deh-domingos-da-silva`** · E. ? **31-X-1734** · n. Braga **13-X-1717** · † ?

Padre natural de **Braga**, entrou na Companhia a **31 de Outubro de 1734** (JS 134, 438v). Chegou em **1743** ao **Hou-pei** (Krahl, p. 17) e em **1745** estava no **Hou-nan** (M 443, 187). O catálogo de **1751** diz que regressara a **Goa** para restabelecer a saúde e o de Goa de **1752** fê-lo **pároco de Salsete**, declarando-o da vice-província da China (JS 134, 438v; Goa 27, 169); é desconhecido de Pf., de W. e de HS 53a, bem como dos catálogos Lus. 1737 e Goa 1735.

**Fontes.** DEHERGNE, *Répertoire*, n.º 769, p. 286 — [doc 65, p. 286](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p286). Cotes: JS 134, 438v; Goa 27, 169.

### José da Silva
**`deh-jose-da-silva`** · E. ? **25-II-1740** · n. Soure, diocese de Coimbra **10-II-1725** · † Portugal, depois de 1782

Padre natural de **Soure** (diocese de Coimbra), entrou na Companhia a **25 de Fevereiro de 1740** (Lus. 48, 276) e embarcou **não sacerdote** em **1749** para a **China** (W 1955), chegando em **1753** (JS 134, 442, 446) e passando ao **Kiang-nan**. Foi preso em **Maio de 1754** e exilado em **Macau**, onde foi de novo preso a **5 de Julho de 1762** e deportado para o **Forte de S. Julião** em **1764**; liberto em **1777**, estava no **seminário de Coimbra** em **1783**. Professou no **colégio de S. José de Macau** a **15 de Agosto de 1761** (Lus. 17a, 56) e morreu em **Portugal depois de 1782** (Pf. 871).

**Fontes.** DEHERGNE, *Répertoire*, n.º 778, p. 288 — [doc 65, p. 288](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p288). Cotes: Lus. 48, 276; Lus. 17 a, 56; W 1955; JS 134, 442, 446; Pf. [871](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p337)

### José de Araújo
**`deh-jose-de-araujo`** · E. ? **27-III-1741** · n. Braga **10-V-1721** · † depois de 1774

Padre natural de **Braga**, entrou na Companhia a **27 de Março de 1741** (JS 134, 441) e embarcou **não sacerdote** em **1749** (W 1974); a notícia dá-lhe os nomes chineses **Lang Jo-chô** (?) e **Tchang Jo-sé**. Chegou a **Macau** em **1751**, destinado ao **Kiangnan**, onde foi preso a **8 de Dezembro de 1753** em **Soochow (Sou-tcheou) fou**; reconduzido a **Macau** em **1755** para a Europa, tornou a entrar secretamente na **China central**, no **Kiangsi** (LSF, 194). Morreu **depois de 1774** (Krahl, p. 113 e 222).

**Fontes.** DEHERGNE, *Répertoire*, n.º 46, p. 53 — [doc 65, p. 53](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p53). Cotes: JS 134, 441; W 1974.

### António Saverio Falcão
**`deh-antonio-saverio-falcao`** · E. ? **10-VII-1743** · n. Manteigas, diocese da Guarda **6-IX-1726** · † depois de 1766

Padre natural de **Manteigas**, na diocese da Guarda («Hantcigas» no original), entrou na Companhia a **10 de Julho de 1743** e embarcou em **1752** para a **China** (W 2022; Lus. 49, 206), chegando por volta de **1754**. Em **1761** estava em **Macau** (JS 98, 74), onde foi preso no **colégio de S. José** a **5 de Julho de 1762**; esteve encarcerado no **Forte de S. Julião** de **Lisboa** até **6 de Setembro de 1767** e foi então exilado em **Itália** (Lus. 41, 100). Era sacerdote desde cerca de **1750** (Lus. 49, 77v) e morreu **depois de 1766** (Pf. 881).

**Fontes.** DEHERGNE, *Répertoire*, n.º 281, p. 124 — [doc 65, p. 124](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p124). Cotes: Lus. 49, 58, 206, 77v; Lus. 41, [100](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1768-T1-China-LUS-41-97.html); JS 134, 446v, 440; JS 98, 74; W [2022](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p86); Pf. [881](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p347)

### José Galvão
**`deh-jose-galvao`** · E. ? **16-X-1743** · n. **6-IV-1727** (naturalidade desconhecida) · † Hangchow **18-XI-1760**

Sacerdote nascido a **6 de Abril de 1727**, entrou na Companhia a **16 de Outubro de 1743** (JS 134, 443; Pf. 881). Embarcou em **1749** (W 1975) e em **1756** estava em **Hengchow**, no **Hukwang** (Krahl, 167). Morreu a **18 de Novembro de 1760** em **Hangchow** (HS 53a, 118), mas Dehergne duvida do lugar — **Hangchow** (Tchö-kiang) ou antes **Hengchow** (Hukwang) — e nota que Lus. 48, 158v e 322v só conhece um P. deste nome nascido a **16 de Setembro de 1709** em **Condeixa** (diocese de Coimbra), entrado a **12 de Novembro de 1725** e sacerdote em **1745**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 348, p. 143 — [doc 65, p. 143](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p143). Cotes: W 1975; HS 53a, 118; JS 134, 443; Pf. [881](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p347); Lus. 48, 158v, 322v.

### Francisco da Silva
**`deh-francisco-da-silva-iii`** · E. ? **3-XI-1745** · n. Vinha da Rainha, diocese de Coimbra **15-XI-1727** · † Europa, depois de 1772

Padre natural de **Vinha da Rainha** (diocese de Coimbra) — «Vilha da Rainha» no original, que Dehergne identificava com Caldas da Rainha —, entrou na Companhia a **3 de Novembro de 1745** (Lus. 49, 58). Embarcou para a **China** em **1754** (W 2070), chegou em **1755** e em **Macau** foi preso a **5 de Julho de 1762**; esteve nas prisões de **Lisboa** de **1764** a **6 de Setembro de 1767**, sendo então deportado para **Itália** (Lus. 41, 100). Professou no **colégio de S. José de Macau** a **16 de Dezembro de 1759**, era sacerdote desde cerca de **1754** (Lus. 49, 78) e assina «Franc. da Sylva» (Lus. 41, 100 diz por erro **8 de Dezembro de 1759**); morreu na **Europa depois de 1772** (Pf. 871).

**Fontes.** DEHERGNE, *Répertoire*, n.º 775, p. 287 — [doc 65, p. 287](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p287). Cotes: Lus. 49, 58, 78; Lus. 24, 283; Lus. 41, [100](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/indexes/catalogos/1768-T1-China-LUS-41-97.html); W [2070](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p87); Pf. [871](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p337)

### Agostinho de Avellar
**`deh-agostinho-de-avellar`** · E. ? **7-XII-1745** · n. Lisboa **8-VIII-1725** · † Hukwang **1788**

Padre natural de **Lisboa** (nome chinês **Ting**), entrou na Companhia a **7 de Dezembro de 1745** (JS 134, 443) e figura no catálogo da vice-província da China de **1752**. Foi missionário no **Hunan** em **1761** e em **1767** estava em «**U Cham fu**» = **Wuchang** (Hisp. 34 II, 476); já era sacerdote em **1752**, quando entrou no segundo ano de teologia em **Goa** (Goa 27, 168v e 169v). Morreu em **1788** no **Hukwang** (carta do P. António de Gouveia, 8 de Novembro de 1788; Pf. 879).

**Fontes.** DEHERGNE, *Répertoire*, n.º 54, p. 56 — [doc 65, p. 56](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p56). Cotes: JS 134, 443; Goa 27, 168v, 169v; Pf. [879](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p345)

### Manuel de Silva
**`deh-manuel-de-silva`** · E. ? **6-VIII-1747** · n. Tomar **6-V-1726** · † ?

Irmão coadjutor natural de **Tomar**, entrou na Companhia a **6 de Agosto de 1747** (Lus. 48, 364) e pediu a **China**; a notícia escreve também **Manuel de Sylva**. Embarcou em **1751** (W 2005 diz que para o **Japão**), como **farmacêutico**; por volta de **1768** ofereceu-se como **voluntário** para as missões da **China**, na qualidade de **médico** (Krahl, 132). A notícia distingue-o de um homónimo nascido em **Coimbra** a **13 de Dezembro de 1697**, entrado a **29 de Março de 1712** e morto a **1 de Dezembro de 1771** em **Castelgandolfo** (HS 53a, 185).

**Fontes.** DEHERGNE, *Répertoire*, n.º 771, p. 287 — [doc 65, p. 287](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p287). Cotes: Lus. 48, 364; W [2005](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p85); HS 53a, 185.

### Manuel da Costa
**`deh-manuel-da-costa`** · E. ? **9-XII-1748** · n. Figueiró, diocese de Coimbra **16-XI-1733** · † ?

Natural de **Figueiró** (diocese de Coimbra), nasceu a **16 de Novembro de 1733** e entrou no **noviciado para a China** a **9 de Dezembro de 1748** (W, p. 426); em **1749** era «**miss. sinensis**» (Lus. 49, 55v), mas a notícia marca-o como «P.?». Dehergne pergunta se será o P. **Manuel da Costa** que morreu a **9 de Março de 1792**, no exílio, em **Urbania** (Itália), sem o dar como certo.

**Fontes.** DEHERGNE, *Répertoire*, n.º 215, p. 103 — [doc 65, p. 103](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p103). Cotes: W, p. 426; Lus. 49, 55v.

### André Fernandes
**`deh-andre-fernandes-ii`** · E. ? · † China **1661**

A notícia reduz-se à referência de **HS 48**, que cita um P. deste nome morto em **1661** «**en Chine**», talvez em **Macau**. Dehergne esclarece que **não** é o André Fernandes natural de **Viana do Alentejo** (diocese de Évora), nascido em **1607**, entrado a **2 de Abril de 1622** e nomeado por D. João IV **bispo do Japão** em **1649** — nomeação recusada por Roma —, que se tornou depois **confessor do rei** e morreu em **Lisboa** a **27 de Outubro de 1660** (AnG 635-638; Lus. 58 II, 433-438).

**Fontes.** DEHERGNE, *Répertoire*, n.º 289, p. 125 — [doc 65, p. 125](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p125). Cotes: HS 48; AnG 635-638; Lus. 58 II, 433-438.

### António da Costa
**`deh-antonio-da-costa-i`** · E. ? · † Fukien (rio «Tchintcheou») **1611**

Irmão coadjutor de que a notícia apenas regista a morte em **1611**, no rio «**Tchintcheou**», no **Fukien**, **a caminho do Japão**. Dehergne remete para a notícia de **António de Abreu** (vd. Pf. 125; Schütte, 343).

**Fontes.** DEHERGNE, *Répertoire*, n.º 205, p. 101 — [doc 65, p. 101](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p101). Cotes: Pf. [125](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p164); Schütte, 343.

### Diogo Lopes
**`deh-diogo-lopes`** · E. ?

Padre português, também chamado **Jacques**; segundo Pfister (Pf. 367), teria chegado à **China em 1664**. Dehergne não o encontra, porém, nos catálogos de **Goa de 1662 e 1667**, nem nos da **China de 1660 e 1666**, nem no do **Japão de 1666**, pelo que a chegada permanece duvidosa.

**Fontes.** DEHERGNE, *Répertoire*, n.º 486a, p. 193 — [doc 65, p. 193](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p193). Cotes: Pf. [367](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p406); catálogos de Goa 1662 e 1667, da China 1660 e 1666 e do Japão 1666.

### Francisco da Silveira
**`deh-francisco-da-silveira`** · E. ?

Padre português, destinado à **China** por volta de **1768** (Krahl, 132), mas sem confirmação de chegada: Dehergne não o identifica. O único padre conhecido com este nome — nascido nos **Açores** a **2-X-1718**, entrado a **8-X-1735**, professo em **Recife** a **2-II-1753**, deportado em **1760** e morto em **Urbania**, também chamado Francisco da Silveira Facondes — é, segundo o autor, um missionário do **Brasil**, e não o destinado à China.

**Fontes.** DEHERGNE, *Répertoire*, n.º 779a, p. 289 — [doc 65, p. 289](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p289). Cotes: Krahl, 132.

### José Coelho
**`deh-jose-coelho`** · E. ?

Frade coadjutor, marcado para a **vice-província da China**; em **1731** e **1735** diz-se que passou à **província de Goa** (Goa 27, 161v e 165v). Em **1731** residia na **casa professa de Goa** como **sócio do procurador do Malabar** (Goa 27, 160).

**Fontes.** DEHERGNE, *Répertoire*, n.º 187, p. 96 — [doc 65, p. 96](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p96). Cotes: Goa 27, 160, 161v, 165v.

### José de Almeida
**`deh-jose-de-almeida-i`** · E. ?

Padre português, também escrito **Almeyda**; chegou em **1640** (lugar não indicado) e cerca de **1645** estava em **Pequim**. Em **1648** encontrava-se em **Macau** (JS 134, 337) e a **19-III-1663** na **missão de Cantão** (JS 25, 279).

**Fontes.** DEHERGNE, *Répertoire*, n.º 20, p. 46 — [doc 65, p. 46](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p46). Cotes: JS 25, 279; JS 134, 337.

### João Alberto
**`deh-joao-alberto`** · E. ? · † Fukien (rio de «Tchin-tcheou») **1611**

Embarcou a **25-III-1602** na *Nossa Senhora da Paz*, ainda não sacerdote (W 441). Morreu em **1611** no **rio de «Tchin-tcheou», no Fukien**, a caminho do **Japão**; para o episódio, Dehergne remete para a notícia de **António de Abreu** (Pf. 125).

**Fontes.** DEHERGNE, *Répertoire*, n.º 13, p. 43 — [doc 65, p. 43](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p43). Cotes: W [441](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p37); Pf. [125](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p164)

### João Cortes
**`deh-joao-cortes`** · E. ?

Escolástico português; a única informação que Dehergne recolhe é a de JS 122, 312, que fala deste «estudante venido de Macau a Hamcheu» — isto é, chegado de **Macau** a **Hangchow**, no **Chekiang** — na **carta anual de 1648**. O autor conclui: «C'est tout ce que nous en savons».

**Fontes.** DEHERGNE, *Répertoire*, n.º 201, p. 100 — [doc 65, p. 100](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p100). Cotes: JS 122, 312.

### João de Borgia Kouo
**`deh-joao-de-borgia-kouo`** · E. ? · † Macau **13-XII-1722**

Conhecido pelo nome chinês **Kouo**; passou **sete anos no Hainan** e depois foi a «**Foxan**» (**Fatshan**), no **Kwangtung**; em **1703** estava em **Macau** e em **1708** no **Sião** (JS 25, 264v). Morreu em **Macau** a **13-XII-1722** (JA 49-VI-6, f. 224v). Dehergne identifica-o, com reserva, com o P. João Borja nascido a **29-VIII-1676**, entrado a **10-VII-1696**, embarcado não sacerdote com **Miguel Amaral** em **1699** e professo em **Macau** a **2-VII-1712** (Lus. 24, 47); nota ainda que JS 25, 246v cita um irmão João Borja estudando em **Goa** em **1700**, e que JS 25, 252 refere em **1703** um P. João de Borja nascido em **1670** e entrado em **Évora** a **10-VII-1697**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 103, p. 70 — [doc 65, p. 70](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p70). Cotes: JA 49-VI-6, f. 224v; JS 25, 246v, 252, 264v; Lus. 24, 47.

### Manuel Oliveira
**`deh-manuel-oliveira`** · E. ? · † Bolonha **24-X-1774**

Padre português, também chamado **Emmanuel Oliveira «da China»**: morreu em **Bolonha** a **24-X-1774** (Lus. 40, 75a), donde Dehergne se pergunta se teria ido à **China**. Encontra um padre do mesmo nome, nascido a **23-VI-1738**, «Torreselensis» (do bispado de **Coimbra**), entrado a **1-X-1753**, que estava em **Bolonha** em **1770** (Lus. 49, 322v; Pf. 305), sem afirmar que seja o mesmo.

**Fontes.** DEHERGNE, *Répertoire*, n.º 596, p. 227 — [doc 65, p. 227](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p227). Cotes: Lus. 40, 75a; Lus. 49, 322v; Pf. [305](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p344)

### Manuel Pinto
**`deh-manuel-pinto-i`** · E. ? · n. c. **1575** (naturalidade desconhecida) · † Costa de Fukien **1611**

Frade coadjutor português, nascido por volta de **1575**; foi morto em **1611** na **costa do Fukien**, massacrado, a caminho do **Japão** (Pf. 125; cf. a notícia de **António de Abreu**). HS 43, 57v coloca a morte entre **1611** e **1619**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 645, p. 243 — [doc 65, p. 243](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p243). Cotes: HS 43, 57v; Pf. [125](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p164)

### Mateus de Sequeira
**`deh-mateus-de-sequeira`** · E. ?

Padre português, também escrito **Sequeyra**; assina em **Pequim** depois do P. de Almeida a **9-XII-1780** (Rochemonteix, 525), a **18-V-1781** (ASJFN 906-VII, f. 112) e a **25-VI-1781** (B. Inst., ms 1519, f. 235, 241). Dehergne conclui: «C'est tout ce que nous en savons».

**Fontes.** DEHERGNE, *Répertoire*, n.º 762, p. 284 — [doc 65, p. 284](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p284). Cotes: Rochemonteix, 525; ASJFN 906-VII, f. 112; B. Inst., ms 1519, f. 235, 241.

### Pedro da Costa
**`deh-pedro-da-costa-ii`** · E. ?

Padre português; chegou em **1694** e cerca de **1723** estava no **Chekiang (Tchô-kiang)** e no **Kiang-nan**, de onde seria exilado a **Cantão** (LE, ed. de 1819, X, 535). Em **1724** prestou juramento em «**Kamcheu**» (**Kan-tcheou**), no **Kiangsi** (AN: K 1375, n.º 77); Pfister regista a forma d'Acosta (Pf. 467).

**Fontes.** DEHERGNE, *Répertoire*, n.º 217, p. 104 — [doc 65, p. 104](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p104). Cotes: AN K 1375, n.º 77; LE X, 535; Pf. [467](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p506)

### B.2 — lugar de entrada fora de Portugal (16)

Entraram em **Goa** (10), **Macau** (3), no **Japão** (2) ou na **Índia** (1) — sobretudo
missionários já no Oriente quando entraram na Companhia. Biografias pela ordem da data de entrada.

### Álvaro Ferreira
**`deh-alvaro-ferreira`** · E. Goa **25-XI-1548**

«Juvenis hidalgo», entrou em **Goa** a **25 de Novembro de 1548**, destinado à China. Em **1552**
estava em **Sanciam (Shangchuan)**, onde S. Francisco Xavier o encontrou desanimado e o mandou de
volta a **Goa** (S. Q. 4056, 4923). A notícia é breve e não regista naturalidade nem morte.

**Fontes.** DEHERGNE, *Répertoire*, n.º 297a, p. 128 — [doc 65, p. 128](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p128). Cotes: —.

### Gaspar de Vilela
**`deh-gaspar-de-vilela`** · E. Índia **1553** · n. Avis, diocese de Évora 1526 · † Goa 1572

Natural de **Avis** (diocese de Évora), **1526**; entrou na Companhia nas **Índias** em **1553** — e
não em Coimbra. Chegou a **Sanciam** em **1555** e em **1556** estava em **Lampacao**, onde Luís Fróis
o encontrou com o P. Belchior Nunes Barreto; no verão de **1556** passou ao **Japão**, onde ficou até
ao fim de **1570**. Regressou então às **Índias**, estava em **Goa** em **1571** e morreu em **Goa** em
**1572**. Goa 24, 4v coloca-o no Japão já em **1555**, e Rivière dá o seu embarque em **1551**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 890, p. 331 — [doc 65, p. 331](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p331). Cotes: DI VII, [613](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1566-1569/p693); DI VIII, [576](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1569-1573/p673), [577](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1569-1573/p674); W II, 620; Goa 24, 4v, 61.

### Fernão Mendes Pinto
**`deh-fernao-mendes-pinto`** · E. Goa **1554** · n. Montemor-o-Velho, diocese de Coimbra 1515 · † Almada 8-VII-1583

Natural de **Montemor-o-Velho** (diocese de Coimbra), **1515**; a sua presença na **Ásia** está
documentada desde **1537**, esteve no **Japão** em **1554** e **1556** e na **China** em **1555** e
**1556**, e em **1558** estava em **Portugal**. Entrou na Companhia em **Goa**, em **1554**, e morreu em
**Almada** a **8 de Julho de 1583**. A notícia de Dehergne é sobretudo bibliográfica: elenca as edições
e traduções da *Peregrinação* e remete para DI III, 8, 852.

**Fontes.** DEHERGNE, *Répertoire*, n.º 543, p. 211 — [doc 65, p. 211](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p211). Cotes: DI III, [8](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1553-1557/p94), [852](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1553-1557/p938)

### Estêvão de Góis
**`deh-estevao-de-gois`** · E. Goa **II-1554** · n. Moura, diocese de Évora 1526 · † Costa da Pescaria 1588

Natural de **Moura** (diocese de Évora), **1526**; entrou em **Goa** em **Fevereiro de 1554**,
destinado ao **Japão**. Catequista («dogique»), veio com o P. Belchior Nunes Barreto (**1551**) e
aprendeu chinês em **Cantão**, sem êxito, no fim de **1555** e de **Junho de 1556** a **1557**; doente,
voltou a **Goa** para se tratar. Esteve na **Costa da Pescaria** em **1584**; era padre c. **1564** e fez
os votos de coadjutor espiritual em **1576** (DI X, 761, 934), morrendo em **1588** na **Costa da
Pescaria**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 367, p. 149 — [doc 65, p. 149](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p149). Cotes: DI IX, [739](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1573-1575/p809); DI X, [761](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1575-1577/p831), [934](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1575-1577/p1004); Goa 24, 144, 183; HS 42, 27v; Pf. [8](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p47)

### Francisco Cabral
**`deh-francisco-cabral`** · E. Goa **XII-1554** · n. Ilha de S. Miguel, Açores 1528 · † Goa 16-IV-1609

Natural da **ilha de S. Miguel** (**Açores**), **1528**, filho do desembargador Aires Pires Cabral;
entrou na Companhia em **Dezembro de 1554**. Chegou a **Macau** em **Agosto de 1568** e a **18 de Junho
de 1570** partiu para o **Japão** como superior da missão; foi **vice-provincial do Japão** (1582,
1584), **reitor do Colégio de Macau** e **superior da missão da China** (1582, 1585). Esteve em
**Shiuhing (Tchao-k'ing fou)** a **21 de Novembro de 1584** e passou de **Macau** a **Goa** em
**Dezembro de 1586**; foi **provincial das Índias** (1592, 1597) e **superior da casa professa de
Goa** (1606). Professou em **Macau** em **1569** e morreu em **Goa** a **16 de Abril de 1609**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 125, p. 78 — [doc 65, p. 78](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p78). Cotes: DI III (passim); Pf. [18](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p57); JA 49-VI-8, f. 103-111.

### Luís de Almeida
**`deh-luis-de-almeida`** · E. Japão **1556** · n. Lisboa 1525 · † Amakusa X-1583

Natural de **Lisboa**, **1525**; entrou na Companhia no **Japão** em **1556**. Estivera em **Lampacao**
em **1555** e em **Kagoshima**, e Dehergne cita-o como missionário do **Japão** pelas suas ligações às
origens da história de **Macau** e ao apostolado dos hospitais no **Extremo Oriente**; nota ainda que
Lus. 58, 88-95 o diz, erradamente, irmão coadjutor. Morreu em **Amakusa** em **Outubro de 1583**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 25, p. 47 — [doc 65, p. 47](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p47). Cotes: Lus. 58, 88-95.

### André Pinto
**`deh-andre-pinto`** · E. Goa **V-1557** · n. Porto c. 1538 · † Macau 1588

Natural do **Porto**, c. **1538**; entrou em **Goa** em **Maio de 1557**. Em **1562** estava em
**Malaca** e chegou a **Macau** a **25 de Agosto de 1563** com os PP. Francisco Pérez e Manuel
Teixeira, na embaixada de Diogo Pereira; escreveu de **Cantão** a **30 de Novembro de 1564** e fez uma
relação sobre **Macau** em **1568**. Esteve em **Goa** (**1569**), no **Japão** (**1577**) e acompanhou
Ruggieri a **Cantão** em **1581**; em **1584** estava em **Macau**, encarregado da procura das missões
da **Índia** e do **Japão**. Era sacerdote em **1576** (em todo o caso, antes de **1584**) e morreu em
**Macau** em **1588**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 640, p. 242 — [doc 65, p. 242](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p242). Cotes: DI V, [721](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1561-1563/p805), [724](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1561-1563/p808); DI VI, [9](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1563-1566/p83), [842](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1563-1566/p916); DI VIII, [423](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1569-1573/p520), [699](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1569-1573/p796), [766](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1569-1573/p863); JS 5, 152-160; JS 9 I, 51v; Goa 24 I, 111-112, 183; Pf. [9](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p48)

### Francisco Pires
**`deh-francisco-pires`** · E. Goa **13-I-1579** · n. 1563 (naturalidade desconhecida) · † Macau 26-VII-1632

Nascido c. **1563**, sem naturalidade conhecida, passou às **Índias** em **1578** e entrou em **Goa** a
**13 de Janeiro de 1579**. Acompanhou Ruggieri à feira de **Cantão** durante dois meses, no fim de
**1581**. Era sacerdote em **Macau** em **1596** e regressou a **Nagasaki** a **14 de Agosto de 1596**;
deixou memórias (*Pontos do que me alembrar*), então em impressão por Schütte. Morreu em **Macau** a
**26 de Julho de 1632**; Dehergne distingue-o de dois irmãos coadjutores portugueses homónimos.

**Fontes.** DEHERGNE, *Répertoire*, n.º 650, p. 244 — [doc 65, p. 244](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p244). Cotes: Goa 24, 147; Lus. 42, 14v; Lus. 42, 15; Lus. 25, 3.

### António de Abreu
**`deh-antonio-de-abreu`** · E. Goa **XII-1579** · † Changchow, China 1611

Entrou em **Goa** em **Dezembro de 1579** e embarcou, **não sacerdote**, a **25 de Março de 1602** no
*S. Valentim* (W 486). Fez os votos em **Negapatam** a **6 de Janeiro de 1604** e assinava «Antonius
Dabreu». Morreu em **1611** na ribeira de «Chincheo» — **Changchow** (Tchang-tcheou), ou talvez
**Chuanchow** (Ts'iuen-tcheou), no **Fukien** —, a caminho do **Japão**; HS 43, 57 diz **1612**.
Dehergne distingue-o do provincial de Portugal homónimo.

**Fontes.** DEHERGNE, *Répertoire*, n.º 1, p. 77 — [doc 65, p. 77](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p77). Cotes: DI XII, [612](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1580-1583/p681), [54](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1580-1583/p123); W [486](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p39); Lus. 3, 82; Lus. 43 II, 509v; HS 43, 57; Pf. [125](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p164); Goa 24 II.

### João Rodrigues Tçuzu
**`deh-joao-rodrigues-tcuzu`** · E. Japão **XII-1580** · n. Sernancelhe, diocese de Lamego 1561 · † Macau 1-VIII-1633

Natural de **Sernancelhe** (diocese de Lamego), **1561**; chegou ao **Japão** em **1576** e entrou na
Companhia em **Dezembro de 1580**. Foi **procurador do Japão** (1591, 1596) e **procurador da missão**
(1591, 1626), esteve em **Macau** em **1594** e no **Japão** em **1596**, e partiu de **Macau** em
**1610**. Esteve em **Pequim** em **Dezembro de 1628** e **Agosto de 1630**, e fizera os votos em
**Nagasaki** a **10 de Junho de 1601**; tinha o nome chinês **Lou Jo-han**. A notícia de Dehergne é
sobretudo bibliográfica (um estudo sobre o seu relato da poesia japonesa em MNipp 26, Streit V, 1497 e
Schütte, 998-999); morreu em **Macau** a **1 de Agosto de 1633**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 706, p. 265 — [doc 65, p. 265](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p265). Cotes: —.

### Bento de Góis
**`deh-bento-de-gois`** · E. Goa **III-1588** · n. Vila Franca do Campo, ilha de S. Miguel, Açores 1563 · † Sou-tcheou do Kan-sou 11-IV-1607

Natural de **Vila Franca do Campo** (ilha de S. Miguel, **Açores**), **1563**; soldado nas **Índias**,
entrou como irmão coadjutor em **1584**, saiu para se fazer sacerdote e reentrou em **1588**, pedindo as
missões do **Grão Mogol**. Chegou a **Lahore** em **1598**, à corte de Akbar, e tornou-se seu embaixador
em **Goa** em **Maio de 1601**; de **Agra** partiu a **29 de Outubro de 1602** para o «Cathay»,
disfarçado de mercador arménio sob o nome de Abdullah Isai, passando por **Lahore** (**8 de Dezembro de
1602**), **Yarkand** (fim de **Novembro de 1603**), o **Pamir**, **Tourphan**, **Hami** (**17 de Outubro
de 1605**), **Kia-yu-louan** e **Suchow do Kan-sou** (**22 de Dezembro de 1605**). Identificou o
«Cathay» com a **China** e «Cambalik» com **Pequim**. Fez os votos em **Lahore** a **13 de Junho de
1598** e morreu em **Sou-tcheou do Kan-sou** a **11 de Abril de 1607**, «in Cathaio».

**Fontes.** DEHERGNE, *Répertoire*, n.º 366, p. 149 — [doc 65, p. 149](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p149). Cotes: Lus. 25, 119; HS 43, 58; Pf. [95](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p134)

### João Belchior Ribeiro
**`deh-joao-belchior-ribeiro`** · E. Macau **1610** · n. Torrados, diocese de Braga 1589 · † Cochinchina 5-X-1671

Irmão coadjutor natural de **Torrados** (diocese de Braga), **1589**; entrou em **Macau** em **1610** e
chegou em **1622**. Esteve na **Cochinchina** em **1624** e, segundo o catálogo do Japão de 1650, passou
três anos na missão da **China**; foi enfermeiro e **procurador da vice-província da China** em
**Macau**, onde se encontra pelo menos de **1649** a **1665**. Fez os votos a **29 de Setembro de 1622**
e morreu a **5 de Outubro de 1671** (na **Cochinchina**, segundo Pfister), sendo enterrado em **Macau**.
O catálogo de 1669 diz que foi três anos na missão da China, catorze anos sócio do procurador do Japão
e seis enfermeiro; o seu nome chinês era **Li Pei-tou**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 678, p. 255 — [doc 65, p. 255](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p255). Cotes: JS 25, 116v, 153, 162, 186, 199; JS 26, 20, 29, 32; HS 49; Pf. [183](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p222); Goa 25.

### Sebastião de Almeida
**`deh-sebastiao-de-almeida`** · E. Goa **1637** · n. Lajes, Seia 1622 · † ? 1683 (depois de 1682)

Natural de **Lajes** (Seia), **1622**, entrou na Companhia em **Goa em 1637** (Goa 25,
122v), onde foi **reitor**. Embarcou no *S. Pedro de Alcântara* a **20 de Abril de 1665**
(W 1068); nomeado **procurador**, foi a **Roma** e regressou, embarcando a **22 de Abril de
1668** (W 1102a) como **bispo eleito do Japão** — nunca sagrado. Foi **visitador da China e
do Japão** a partir de **25 de Janeiro de 1674** (JS 25, 293), de facto de **1677 a 1680**,
e escreveu de **Pequim a 13 de Janeiro de 1678** (JS 124, 114); professou em **Goa a 2 de
Dezembro de 1659** (Lus. 7, 271). Morreu depois de **1682**; HS 49, 242v diz em **1683**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 26, p. 48 — [doc 65, p. 48](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p48). Cotes: JS 25, 293; JS 124, 114; JS 19, 80v; Goa 25, 122v; W [1068](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p56), 1102a; Lus. 7, 271; HS 49, 242v.

### Manuel Camaya
**`deh-manuel-camaya`** · E. Goa **1681** · n. Lisboa 1662 (ou 1663) · † Cantão 6-I-1728 (sepultado em Macau)

Natural de **Lisboa**, **1662** ou **1663** — se a entrada foi realmente em **Goa** em
**1681**, teria nascido em **1667** (Goa 25, 322) —, entrou na Companhia em **1681**: a
**3 de Novembro** (JS 25, 233), a **12 de Novembro** (JS 25, 278) ou em **1682**
(JS 25, 244v). Chegou ao **Kwangsi em 1696**, estava em **Macau em 1697** e em
**Limchow, Kwangtung, em 1700 e 1722**; em **1724** foi **exilado em Cantão**. Professou
como **coadjutor espiritual a 15 de Agosto de 1699** e morreu no **Cantão a 6 de Janeiro de
1728**, sendo sepultado em **Macau a 22 de Janeiro** (AHU ms 1659, f° 112). Dehergne nota
que HS 50 o não cita e que JS 134, 422 o chama por distracção, em **1725**, P. Emeric
Camaya.

**Fontes.** DEHERGNE, *Répertoire*, n.º 131, p. 80 — [doc 65, p. 80](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p80). Cotes: JS 25, 233, 244v, 278; JS 134, 422; Goa 25, 322; HS 50; Pf. [481](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p520)

### Veríssimo de Carvalho
**`deh-verissimo-de-carvalho`** · E. Macau **1727** · n. Lisboa 10-VIII-1708 · † ? 1744 (ou 1745)

Natural de **Lisboa**, **10 de Agosto de 1708**, veio à **China em 1725** na comitiva do
embaixador D. Alexandre Metelo e entrou na Companhia em **Macau em 1727** — não em Lisboa,
sublinha Dehergne. Regressado a **Portugal**, embarcou de novo a **25 de Abril de 1736**
(W 1839) e a **20 de Novembro de 1737** trabalhava no **Kiang-nan** (JS 134, 435v). Morreu em
**1744** ou **1745** (ânua de 1745, do P. Pinheyro).

**Fontes.** DEHERGNE, *Répertoire*, n.º 153, p. 86 — [doc 65, p. 86](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p86). Cotes: W 1839; JS 134, 435v; Pf. [741](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p207)

### António-José Henriques
**`deh-antonio-jose-henriques`** · E. Macau **25-XII-1727** · n. Lisboa 13-VI-1707 · † Soochow fou 13/14-VIII-1748

Natural de **Lisboa**, **13 de Junho de 1707**, veio como **adido de embaixada** e entrou na
Companhia em **Macau a 25 de Dezembro de 1727**; esteve em **Macau** em **1727** e em
**Manila**, e de novo em **Macau a 13 de Outubro de 1737** (JS 134, 435v). Foi **superior da
missão de Nanquim** e **vigário geral de Nanquim a 3 de Novembro de 1744**, sendo **preso a
21 de Dezembro de 1747 em Tongko**, na casa de Philippe Wang, entre **Soochow** e **Kashing**
(M 444, 339-356). Julgado a **14 de Fevereiro de 1748** e condenado à morte, foi **executado
em Soochow fou na noite de 13 para 14 de Agosto de 1748** (SOCP t. 48, 1748, f° 331);
Pfister e outros dão **12 de Setembro de 1748**, e HS 53, 18 tem a gralha de **12 de
Setembro de 1747**, enquanto Dehergne rejeita as indicações de Streit VII, n.º 3315, como
fantasiosas. Era conhecido em chinês por Houang Ngan-to, Wang ou Vang.

**Fontes.** DEHERGNE, *Répertoire*, n.º 401, p. 162 — [doc 65, p. 162](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p162). Cotes: JS 134, 435v; HS 53, 18; Pf. [705](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p171), [714](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p180)

---

## 7. Fontes do arquivo (pha view)

Todos os links desta nota abrem o visualizador servido por `pha serve`
(`http://127.0.0.1:8765/doc/<slug>/pN`). Documentos usados:

| Documento | Conteúdo | Colecção / *slug* | Ligação |
|---|---|---|---|
| **doc 65** | DEHERGNE, Joseph. *Répertoire des Jésuites de Chine de 1552 à 1800* (Roma/Paris, 1973) | `reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800` | [p. 1](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p1) |
| **doc 66** | WICKI, Josef. *Liste der Jesuiten-Indienfahrer 1541-1758* (1967) | `reference-works-wicki-liste-jesuiten-indienfahrer-1967` | [p. 1](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p1) |
| **doc 16** | FRANCO, António. *Synopsis annalium Societatis Jesu in Lusitania* (1726) | `documents-antonio-franco-synopsis` | [p. 1](http://127.0.0.1:8765/doc/documents-antonio-franco-synopsis/p1) |
| **doc 18** | SCHÜTTE, J. F. *Monumenta historica Japoniae* I (1975) | `schute-monumenta-historica-japonica-schutte-medina-mon-hist-japoniae-1553-1654` | [p. 1](http://127.0.0.1:8765/doc/schute-monumenta-historica-japonica-schutte-medina-mon-hist-japoniae-1553-1654/p1) |
| **doc 157** | *Catálogo dos sojeitos que entrarão na Companhia… 1711-1758* (ed. 1911) | `jesuit-catalogues-catalogo-sojeitos-1711-1758-arsi-catalogo-dos-sojeitos-1711-1758` | [p. 1](http://127.0.0.1:8765/doc/jesuit-catalogues-catalogo-sojeitos-1711-1758-arsi-catalogo-dos-sojeitos-1711-1758/p1) |
| **doc 208** | Ibid., continuação (ed. 1911) | `jesuit-catalogues-catalogo-sojeitos-1711-1758-continuacao-1911-arsi-catalogo-dos-sojeitos-1711-1758-continuacao-1911` | [p. 1](http://127.0.0.1:8765/doc/jesuit-catalogues-catalogo-sojeitos-1711-1758-continuacao-1911-arsi-catalogo-dos-sojeitos-1711-1758-continuacao-1911/p1) |
| **doc 251** | BNP, *Pombalina 231* — «Catalogo dos Sogeitos…» (purl.pt/47525) | `jesuit-catalogues-pombalina-231-bnp-pombalina-231-catalogo-dos-sojeitos-1711-1758` | [p. 1](http://127.0.0.1:8765/doc/jesuit-catalogues-pombalina-231-bnp-pombalina-231-catalogo-dos-sojeitos-1711-1758/p1) |
| **doc 198** | RODRIGUES, Francisco; PIRES, B. V. *Jesuítas portugueses, astrónomos na China, 1583-1805* (Macau, 1990) | `reference-works-rodrigues-1990-jesuitas-portugueses-astronomos` | [p. 1](http://127.0.0.1:8765/doc/reference-works-rodrigues-1990-jesuitas-portugueses-astronomos/p1) |
| **docs 68-92** | WICKI (ed.). *Documenta Indica*, vols. I-XVI | `collections/documenta-indica` | (ver índice do arquivo) |
| **docs 1-40 e ss.** | Catálogos da província de Portugal em ARSI (Lus. 39-49), por ano | `collections/jesuit-catalogues/…` | (ver índice do arquivo) |

### Referências citadas nas notícias e onde estão

As obras que Dehergne cita nas notícias (lista de abreviaturas em
`sources/dehergne-0-abrev.cli`, «III. Abréviations et sigles») e a sua localização:

| Abrev. | Obra | No arquivo (pha) | Ligações |
|---|---|---|---|
| **W** | WICKI, *Liste der Jesuiten-Indienfahrer 1541-1758* | doc 66 | [p. 1](http://127.0.0.1:8765/doc/reference-works-wicki-liste-jesuiten-indienfahrer-1967/p1) — cada «W n» ligado à página da entrada n |
| **Pf.** | PFISTER, *Notices biographiques et bibliographiques…* | docs 47 (t. I) e 50 (t. II) | [t. I, p. 1](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1/p1) · [t. II, p. 1](http://127.0.0.1:8765/doc/pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t2/p1) — cada «Pf. n» ligado à página n |
| **DI** | WICKI (ed.), *Documenta Indica*, vols. I-XVI | docs 19, 68-91 | [vol. I](http://127.0.0.1:8765/doc/documenta-indica-documenta-indica-1540-49/p1) — cada «DI v, p» ligado à página p do volume |
| **Franco** (*Imagem da virtude*) | FRANCO, *Imagem da virtude…* (Coimbra 1719, 2 vols.) | docs 54-55 | [Coimbra I](http://127.0.0.1:8765/doc/franco-imagens-franco-imagem-virtude-coimbra-1719-v1/p1) · [Coimbra II](http://127.0.0.1:8765/doc/franco-imagens-franco-imagem-virtude-coimbra-1719-v2/p1) |
| **AnG** | FRANCO, *Annus gloriosus Societatis Jesu in Lusitania* (1720) | não temos | — |
| **Sommervogel** | BACKER-SOMMERVOGEL, *Bibliothèque de la Compagnie de Jésus* | docs 138-149 | [t. I](http://127.0.0.1:8765/doc/reference-works-backer-sommervogel-bibliotheque-compagnie-jesus-backer-sommervogel-bcj-01-abad-boujart/p1) |
| **Streit** (RBS) | STREIT, *Bibliotheca Missionum* | docs 168-172 (vols. 12-14) | [vol. 12](http://127.0.0.1:8765/doc/reference-works-bibliotheca-missionum-bibliotheca-missionum-bd12-1958/p1) |
| **Lus.** | ARSI, *Lusitania* (catálogos da província) | 8 extractos no pha (docs 28, 31, 36, 231, 253-255, 307) e ~290 catálogos no SSD `/Volumes/ARSI` (HTML com imagens embebidas) | cote a cote: pha quando existe; senão `file:///Volumes/ARSI/…/indexes/catalogos/<cota>.html` — [índice ARSI](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/index.html) |
| **JS** | ARSI, *Jap. Sin.* | **não** — SSD externo | — |
| **Goa** | ARSI, *Goa* | **não** — SSD externo | — |
| **HS** | *Historia Societatis* (listas de defuntos) | **não** — ARSI | — |
| **SF** | *Sinica Franciscana* | **não** | — |
| **JA** | *Jesuítas na Ásia* (B. da Ajuda) | só o estudo de Leão 1998 (doc 309) | [p. 1](http://127.0.0.1:8765/doc/ajuda-macau-oriente-leao-1998-macau-e-o-oriente-na-biblioteca-da-ajuda/p1) |
| **AHU** | Arquivo Histórico Ultramarino, ms 1659 | **não** | — |

**Catálogos ARSI: as duas ligações.** As cotes `Lus.` apontam para o catálogo que contém o
fólio citado, por duas vias: (1) os **oito extractos que estão no pha** (colecção
`jesuit-catalogues`: docs 28, 31, 36, 231, 253, 254, 255, 307) abrem no visualizador;
(2) os restantes abrem o **HTML do catálogo no SSD ARSI**
(`file:///Volumes/ARSI/ARSI Lusitania/v2-2025-01-19/indexes/catalogos/<cota>.html`), que
traz as imagens embebidas — só funciona com o disco montado. Quando o fólio não cai em
nenhum catálogo indexado (ou o volume não está digitalizado), a cote fica como texto.
O índice geral do disco é
[`index.html`](file:///Volumes/ARSI/ARSI%20Lusitania/v2-2025-01-19/index.html).

**Abreviaturas das cotes** (as que Dehergne usa nas notícias): **Lus.** = ARSI,
*Lusitania*; **JS** = ARSI, *Jap. Sin.*; **Goa** = ARSI, *Goa*; **DI** = *Documenta
Indica*; **W** = Wicki, *Liste*; **Pf.** = Pfister, *Notices biographiques et
bibliographiques sur les jésuites de l'ancienne mission de Chine*; **HS** = *Historia
Societatis Iesu*; **SF** = *Sinica Franciscana*; **JA** = ARSI, *Jap. Sin.* (série de
letters); **LSF** = *Lettres édifiantes et curieuses*; **AN** = Archives Nationales
(Paris); **SOCP** = *Scritture Originali della Congregazione dei Propaganda Fide*.

## 8. Reproduzir

- Script: [`build_portugal_china_note.py`](build_portugal_china_note.py) — reconstrói a
  população (entradas em Portugal), a presença na China, as páginas das notícias e as
  tabelas de apoio. As biografias foram redigidas a partir das notícias (atributo
  `dehergne/obs`) e dos atributos estruturados, e não são geradas pelo script.
- Para reabrir o visualizador: `pha serve` (porta 8765) na raiz do arquivo.
- Fichas de lugar de entrada: `../portugal-no-entry/` (notas `deh-<id>.md`).
- Recorte de Coimbra (63 casos, biografias anteriores a esta nota):
  [`../coimbra-china/coimbra-china.md`](../coimbra-china/coimbra-china.md).
- Comparação com o *Catálogo dos padres jesuítas portugueses que trabalharam na China*
  de B. V. Pires (1956), doc 340 do arquivo — 190 entradas confrontadas com esta lista:
  [`../pires-1956/comparacao.md`](../pires-1956/comparacao.md).
- Livro estatístico irmão (246 residentes na China, distribuição por casa de entrada e
  motivos de exclusão): [`portugal_china.xlsx`](portugal_china.xlsx) e
  [`build_portugal_china.py`](build_portugal_china.py).
