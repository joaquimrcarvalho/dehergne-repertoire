# Entrados em Coimbra com atividade na China

**Répertoire de Dehergne, 1542-1800** — lista cronológica, biografias breves e
referências do arquivo (pha view).

*Nota preparada a 29 de Novembro de 2026 · base: `database/sqlite/dehergne_repertoire_mbook_air.sqlite`
(importação de 28-XI-2026, commit `71548152`) confrontada com os `.cli` actuais de `sources/`,
incluindo as correcções de naturalidade ainda não importadas (28-29-XI-2026).*

---

## 1. O que está aqui

Dos **114** Jesuítas que o *Répertoire* de Joseph Dehergne dá como entrados em
**Coimbra** (atributo `jesuita-entrada` com valor `Coimbra`), esta nota reúne os
**63 com presença documentada em China continental**. Os restantes estão nos
apêndices:

| | pessoas |
|---|---:|
| entrados em Coimbra (base actual) | **114** |
| — com presença documentada em **China continental** | **63** ← esta lista |
| — só **Macau** (porto, colégio, seminário, procuradoria) | 25 |
| — sem qualquer presença na China (Índia, Japão, Europa, viagem) | 26 |

O total de 115 registos da base inclui um registo `referido` (António de Abreu,
provincial de Portugal, 1627-1629) que só existe como remissão de outra notícia e
não é contado aqui; daí 114 pessoas.

Os 63 estão ordenados pela **data de entrada em Coimbra** (E.), o eixo mais
uniforme da lista: todos têm entrada, ao passo que a data de chegada à China falta
a muitos.

**Símbolo †** — evidência fina: uma única menção, uma passagem ou uma morte em
trânsito, sem estadia documentada. Estes casos entram na lista por terem lugar
(nomeado) em China continental, mas a biografia diz o que a fonte permite.

## 2. Método

1. **População.** Pessoas com atributo `jesuita-entrada` cujo valor começa por
   `Coimbra` na base do projecto (114 pessoas; inclui não-portugueses que
   entraram no noviciado conimbricense — Francisco Pérez, Michel Trigault,
   Joachim Calmes).
2. **Presença na China.** Atributos de presença (`estadia`, `chegada`, `partida`,
   `morte`, `residencia`, `trajeto`) cujo lugar resolve, pelo `@wikidata` do
   próprio atributo, para **People's Republic of China / Qing / Ming / Yuan**
   (cache `inferences/wikidata-references/locations_wikidata_info.xlsx`), com
   recurso ao topónimo quando não há Q-id (`Cantão`, `Sungkiang`, `Shangchuan`…).
   Valores entre `[ ]` (`[No mar, a caminho da China]`, `[A caminho do Japão]`)
   nunca contam como presença. **Tibete fica de fora** (missão autónoma: António
   de Andrade vai para o apêndice B). **Macau** é contado à parte (apêndice A), como o projecto irmão
   `portugal-china` já fazia.
3. **Biografias.** Resumo em português da notícia de Dehergne (transcrita em
   `sources/dehergne-*.cli`, atributo `dehergne/obs`), confrontada com os
   atributos estruturados da base (datas, lugares, cargos, embarque/Wicki, morte).
   As dúvidas e correcções do próprio Dehergne são assinaladas; não se acrescenta
   informação que não esteja na notícia ou nos atributos.
4. **Referências.** Cada entrada remete para a **página da notícia** no
   visualizador do arquivo (pha view). O bloco *Fontes citadas* reproduce as
   cotes que a notícia invoca (Lus. = ARSI Lusitania; JS = Jap. Sin.; DI =
   *Documenta Indica*; W = Wicki, *Liste der Jesuiten-Indienfahrer*; Pf. =
   Pfister) — é por aí que se segue o rasto documental de cada biografia.

> **Ligação ao arquivo.** Os links `p. N` abrem
> `http://127.0.0.1:8765/doc/<slug>/pN`. O visualizador é servido por
> `pha serve` (porta 8765; ver §7). O *slug* do *Répertoire* é
> `reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800`.

## 3. Nota sobre as fontes e a base

- **Os números de notícia impressos** no *Répertoire* saltam, na página 287, de
  771 para 712 e 713 (e 715): são gralhas da impressão por **772, 773 e 775**. A
  transcrição do projecto usa os números lógicos (772: Feliciano da Silva; 773:
  Francisco da Silva I), que é o que aqui se cita.
- **Correcções recentes ao `.cli`** já reflectidas nesta nota: naturalidade de
  José de Sousa (**Murça**, não «Múrcia»), de Francisco Alberto, de Manuel da Mata
  e outros (ver o diff de `sources/dehergne-*.cli`, 28-29-XI-2026).
- **Lugares de entrada inferidos** pelo projecto `portugal-no-entry` (BNP
  Pombalina 231, catálogos ARSI Lus. 44-49) estão na base e portanto nesta lista;
  quando a notícia de Dehergne só dizia «E. <ano>», a entrada em Coimbra vem
  desses veredictos (as fichas respectivas estão em `../portugal-no-entry/`).

## 4. Resumo cronológico

| # | E. Coimbra | Nome | Na China (primeiros lugares) | † |
|---:|---|---|---|---|
| 1 | 1542 (Goa 1548) | Pedro de Alcáçova | Shangchuan | † |
| 2 | 1543-III-11 | Belchior Nunes Barreto | Cantão, Kwangtung… |  |
| 3 | 1543-IV-25 | Belchior Miguel Carneiro Leitão | Cantão |  |
| 4 | 1544-I-25 | Francisco Pérez | Cantão |  |
| 5 | 1550-I-3 | Cristóvão da Costa | Cantão |  |
| 6 | 1557-VIII-5 | Amador da Costa | China | † |
| 7 | 1568-XII-28 | Rui Barreto | Fukien |  |
| 8 | 1576-I-4 | António de Almeida | Cantão, Kwangtung, (Residência de Shiuchow, Chao-tcheou)… |  |
| 9 | 1583 | João da Rocha | Changchow, Fukien, Chao-tcheou… |  |
| 10 | 1584 | João Soeiro | Nanchang (Nan-tch'ang fou) |  |
| 11 | 1584-I-14 | André Palmeiro | Kiating, Pequim |  |
| 12 | 1588 | Pedro Ribeiro | Hangchow, Kiang-nan… |  |
| 13 | 1589-III | Gaspar Ferreira | Cantão, Honan… |  |
| 14 | 1593-II-2 | Manuel Dias, o Novo | Foochow fou, Fukien, Hangchow… |  |
| 15 | 1593-XII-15 | Feliciano da Silva | Hangchow, Nanquim… |  |
| 16 | 1601 | Simão Antunes | Fukien (rio Tchin-tcheou) | † |
| 17 | 1606-I-13 | Simão da Cunha | Fukien, Hangchow… |  |
| 18 | 1610 | Francisco Furtado | Hangchow, Kiating, Kiangnan… |  |
| 19 | 1618-I-9 | Michel Trigault | Cantão, Kiangchow… |  |
| 20 | 1625 | Gabriel de Magalhães | Chengdu, Sichuan, Hangchow… |  |
| 21 | 1629-V-10 | Matias da Maia | Hainan, Kanchow |  |
| 22 | 1635 | Pedro Zuzarte | Cantão | † |
| 23 | 1636 | Feliciano Pacheco | Cantão, Hwaian… |  |
| 24 | 1637 | Gonçalo de Oliveira | Nanquim | † |
| 25 | 1638 | Manuel Jorge | Cantão, Hangchow… |  |
| 26 | 1640 | André Ferrão | Foochow (Fou-tcheou fou, Fukien), Hwaian (Houaingan fou), Kiang-sou |  |
| 27 | 1649 | José de Magalhães | Cantão |  |
| 28 | 1655 | Manuel de Pereira | Shanghai |  |
| 29 | 1659-X-15 | Simão Rodrigues | Foochow, Fukien, Foukien… |  |
| 30 | 1661-IX-25 | Tomé (Sancho) Pereira | Pequim |  |
| 31 | 1661-XII-17 | José Monteiro | Cantão, Foochow (Fou-tcheou fou), Fukien… |  |
| 32 | 1669-III-19 | António da Silva | Kiang-nan, Nanquim |  |
| 33 | 1673-III | José Soares | Grande Muralha da China, Pequim… |  |
| 34 | 1673-III-15 | Manuel Mendes | Cantão, Kiangnan, Shanghai… |  |
| 35 | 1677-V-27 | Francisco Pinto | Chan-tong, Chen-si… |  |
| 36 | 1677-VII-1 | Miguel do Amaral | Chengting fou, Hopei, Fukien… |  |
| 37 | 1678 | Joachim Calmes | Hainan, Kwangtung |  |
| 38 | 1678 | António Simões | Chengting (Tcheng-ting fou, Hopei), Nanchang… | † |
| 39 | 1678-II-15 | Manuel Osório | Kanchow, Kiangsi, Pequim |  |
| 40 | 1681 | Inácio Lopes | China | † |
| 41 | 1681 | Francisco da Silva | Kiang-nan |  |
| 42 | 1681-VI-12 | António de Barros | Cantão, Pequim… |  |
| 43 | 1681-XI-12 | João Baptista | Hangchow, Nankin, Chenkiang, Tanyang |  |
| 44 | 1682-II-4 | Manuel da Mata | Cantão, Changshu (Tch'ang-chou)… |  |
| 45 | 1684-XII-25 | António Lopes, júnior | China | † |
| 46 | 1686-III-3 | Leonardo Teixeira | China | † |
| 47 | 1692-X-19 | António de Magalhães | Pequim |  |
| 48 | 1693-III-10 | Antão Dantas | Kwangtung, China |  |
| 49 | 1693-X-30 | Manuel Ribeiro, sénior | Cantão, Hainan… |  |
| 50 | 1694-I-30 | Matias Rodrigues | China | † |
| 51 | 1694-IV-28 | José Simões | Lintsing, Nanchang… |  |
| 52 | 1699-IV-24 | António de Melo | Hainan |  |
| 53 | 1704-XII-24 | Luís de Caldas | Cantão, Ganzhou, província de Jiangxi |  |
| 54 | 1704-XII-30 | Manuel Pinto | Sungkiang (Song-kiang fou) |  |
| 55 | 1707-II-17 | Caetano Lopes | Cantão, Kweilin, Kwangsi… |  |
| 56 | 1710-III-1 | Francisco Alberto | Kweilin, Kwangsi, Limchow, Kwangtung |  |
| 57 | 1712-II-12 | Agostinho de Barros | China | † |
| 58 | 1712-II-26 | José de Sousa | China | † |
| 59 | 1712-X-31 | Policarpo de Sousa | Nanquim, Pequim |  |
| 60 | 1724-IV-2 | Manuel de Carvalho | «China» (1750-1762) | † |
| 61 | 1725-V-28 | António Gomes | Kiangnan, Pequim |  |
| 62 | 1736-V-19 | Manuel da Motta | Hou-kouang, Hou-nan | † |
| 63 | 1742-IV-27 | Inácio Pires | Fukien, Kiang-nan… |  |

---

## 5. Lista cronológica — biografias

### 1 · 1542 / 1548 — Pedro de Alcáçova †
**`deh-pedro-de-alcacova`** · E. Coimbra **1542** (reentrou em Goa, 2-V-1548) · n. c. 1523 · † 1579 (Goa?)

Nascido c. 1523, entrou em Coimbra em 1542, saiu, e **reentrou na Companhia em Goa a
2 de Maio de 1548**. Acompanhou S. Francisco Xavier de Goa a Malaca e em 1552 foi ao
Japão (Kagoshima, 14 de Agosto de 1552). Em 1553 voltou do Japão à ilha de **Sanciam
(Chang-tch'ouan, Shangchuan)**, de que tomou o nome, e seguiu para Goa em 1555. Não era
sacerdote, segundo Sommervogel (VIII, col. 1600), contra M 443, 669. Morreu em **1579**
— e não c. 1553, como se repetiu (AHU ms 1659, f. 17; HS 42, 27; Goa 24, 87v; DI XI,
652). A sua presença chinesa reduz-se a Sanciam em 1553, onde tomou o nome.

**Fontes.** DEHERGNE, *Répertoire*, n.º 15, p. 44 — [doc 65, p. 44](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p44). Cotes: DI III, 822; XI, 652; Pf. 5, 8; Schütte, 874; Streit IV, 1399.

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

**Fontes.** DEHERGNE, *Répertoire*, n.º 143, p. 83 — [doc 65, p. 83](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p83). Cotes: DI III, 829; IV, 882; W 47; Pf. 12; Schütte; Manuel Teixeira, *Macau e a sua Diocese* II, 73-83; AHU ms 1659, f. 1-3.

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

**Fontes.** DEHERGNE, *Répertoire*, n.º 628, p. 239 — [doc 65, p. 239](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p239). Cotes: DI IV, 911; VI, 841; VII, 745; W 9; Pf. 9; Schütte, 797; Wicki, AHSI 34 (1965), 36-78.

### 5 · 1550 — Cristóvão da Costa
**`deh-cristovao-da-costa`** · E. Coimbra **3-I-1550** · n. 1529 (ou 1525) · † Macau 1582

Nascido em 1529 (ou 1525), entrou em Coimbra a 3 de Janeiro de 1550. Embarcou a 10 de
Março de 1551 (W 37); esteve em **Malaca de 1561 a 1572** e em 1575 em **Macau**, onde
foi **superior em 1576**. Foi duas vezes a **Cantão** em 1575 — dois meses na primeira,
um mês na segunda (D'Elia I, 140). Sacerdote em Goa, professou os três votos antes de
1558. Morreu em Macau em 1582 (Streit IV, 869 diz 1581 ou 1583, por erro).

**Fontes.** DEHERGNE, *Répertoire*, n.º 209, p. 102 — [doc 65, p. 102](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p102). Cotes: DI X, 505, 698; XII, 6; W 37; JS 7 II, 291; HS 42, 27.

### 6 · 1557 — Amador da Costa †
**`deh-amador-da-costa`** · E. Coimbra **5-VIII-1557** · n. Faial (Açores) 1536 · † Macau 1577

Natural da ilha do Faial (Açores), n. 1536; entrou em Coimbra a 5 de Agosto de 1557 e
em 1569 retomou os estudos escolásticos, destinando-se ao sacerdócio. Embarcou **não
sacerdote** a 7 de Março de 1576 no *Santa Catarina* (W 181). Escreveu «da China» a
23 de Novembro de 1577 (texto publicado em DI X, 1042), descrevendo a viagem até
Malaca e terminando com a chegada do recado do visitador Valignano para partir para a
China, **a caminho do Japão**. Morreu «en Chine» em 1577 — em Macau (DI XI, 550).

**Fontes.** DEHERGNE, *Répertoire*, n.º 203, p. 100 — [doc 65, p. 100](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p100). Cotes: DI X, 1042; XI, 550; W 181; Streit IV, n.º 971; HS 42, 27.

### 7 · 1568 — Rui Barreto
**`deh-rui-barreto`** · E. Coimbra **28-XII-1568** (ou 1572) · n. Mora (Évora) 1552 · † Fukien 1611

Natural de Mora (diocese de Évora), 1552; entrou em Coimbra a 28 de Dezembro de 1568
(ou 1572). Embarcou já sacerdote no *Chagas* a 4 de Abril de 1579 (W 206). Foi
**procurador nas Índias** (1587), esteve no **Japão** em 1594, em **Nagasaki** em 1597
e em **Macau** em 1610. Morreu em **1611, a caminho do Japão**: o navio naufragou no
**Fukien** e foi morto por piratas (DI XI, 24). Dehergne remete para a notícia de
António de Abreu (n.º 1).

**Fontes.** DEHERGNE, *Répertoire*, n.º 79, p. 63 — [doc 65, p. 63](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p63). Cotes: DI XI, 24; W 206; Pf. 125; Schütte, 882; JS 25, 32v.

### 8 · 1576 — António de Almeida
**`deh-antonio-de-almeida`** · E. Coimbra **4-I-1576** · n. Trancoso (Viseu) 1557 · † Shiuchow 17-X-1591

Natural de Trancoso (diocese de Viseu), 1557; entrou em Coimbra a 4 de Janeiro de 1576.
Embarcou **não sacerdote** a 10 de Abril de 1584 no *Relíquias* (W 254) e chegou a
**Macau** a 31 de Julho de 1585. Partiu para **Cantão** a 8 de Outubro de 1585; de 23
de Janeiro a Julho de 1586 esteve em «Ciquione» (**Shaoshing**, Tchö-kiang); de Agosto
de 1588 a Agosto de 1589 em «Sciaochino» (**Shiuhing**, Tchao-k'ing, Kwangtung); em
1589 na residência de «Sciaoceo» (**Shiuchow**, Chao-tcheou). Doente, voltou a Macau
(fim de 1590 a Setembro de 1591) e regressou a Shiuchow, onde **morreu a 17 de Outubro
de 1591**. Sacerdote a 25 de Março de 1585 em Goa.

**Fontes.** DEHERGNE, *Répertoire*, n.º 19, p. 46 — [doc 65, p. 46](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p46). Cotes: DI; W 254; Pf. 42; Schütte, 874; AnG 602; Franco, *Imagem… Coimbra* II, 611.

### 9 · 1583 — João da Rocha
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 694, p. 261 — [doc 65, p. 261](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p261). Cotes: W 290; Lus. 3, 122; D'Elia I, 383; Pf. 67; JS 43, 63.

### 10 · 1584 — João Soeiro
**`deh-joao-soeiro`** · E. Coimbra **1584** · n. Montemor-o-Velho (Coimbra) 1566 · † Macau VIII-1607

Natural de Montemor-o-Velho (diocese de Coimbra), 1566; entrou em Coimbra em 1584.
Embarcou **não sacerdote** a 11 de Abril de 1586 (W 287) e chegou a Macau em Julho/Agosto
de 1591. Esteve em **Nanchang (Nan-tch'ang fou)** a 24 de Dezembro de 1595 e ainda em
1604; em Macau em Maio de 1607. Sacerdote em Macau c. 1595, professou em 1604. Morreu em
**Macau em Agosto de 1607** (D'Elia III, 264; RBS 269), ainda que outras fontes o façam
morrer em Kweilin fou, em Nanchang, ou a 16 de Agosto de 1605 em Macau. O seu *Tratado
para instrução dos catecúmenos* está na BN (Courant 6834-6844 e 9201(6); chin. 9254 é o
*Tratado do Decálogo*).

**Fontes.** DEHERGNE, *Répertoire*, n.º 801, p. 295 — [doc 65, p. 295](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p295). Cotes: W 287; JS 25, 82; D'Elia I, 373; III, 264; Pf. 56; Streit V, 975.

### 11 · 1584 — André Palmeiro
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 606, p. 231 — [doc 65, p. 231](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p231). Cotes: W 625; JS 25, 293; JA 49-V-2 f. 220; 49-V-8 f. 507-535; Pf. 195; Schütte, 986; Margiotti, 57.

### 12 · 1588 — Pedro Ribeiro
**`deh-pedro-ribeiro`** · E. Coimbra **1588** · n. Portalegre 1570 · † Hangchow 1640

Natural de Portalegre, 1570; entrou em 1588 (Lus. 44, 69) — **não** «Petrogam, 1572,
E. 1590» de JS 134, 303. Embarcou **não sacerdote** no *S. João* a 4 de Abril de 1600
(W 420) e chegou a Macau em 1604; a 11 de Abril de 1604 estava em **Nanquim**; em 1613
em **Nanchang (Nan-tch'ang fou)**; em 1615 em Macau; em 1628 em **Shanghai**, depois no
**Kiang-nan e Tchö-kiang**. Sacerdote c. 1604, professou em Namyung («In Nan hium
civitate provinciae Cantonensis») a 24 de Fevereiro de 1617. Morreu em **Hangchow em
1640**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 682, p. 256 — [doc 65, p. 256](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p256). Cotes: W 420; Lus. 44, 69; 4, 18; D'Elia II, 277; Pf. 81.

### 13 · 1589 — Gaspar Ferreira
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 303, p. 129 — [doc 65, p. 129](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p129). Cotes: W 339; JS 134, 303; 25, 65v; Lus. 3, 265; D'Elia II, 279; Pf. 78; Streit V, n.º 2065.

### 14 · 1593 — Manuel Dias, o Novo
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 254, p. 114 — [doc 65, p. 114](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p114). Cotes: W 426; JS 134, 336; Lus. 4, 44; Pf. 106; Streit V, 965-968; Needham IV-3, 578, 586.

### 15 · 1593 — Feliciano da Silva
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 772, p. 287 — [doc 65, p. 287](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p287). Cotes: W 427; Lus. 44, 140v; Pf. 83; AnG 263; HS 43, 57.

### 16 · 1601 — Simão Antunes †
**`deh-simao-antunes`** · E. Coimbra **1601** · † rio «Tchin-tcheou», Fukien 1611

Embarcou **sendo noviço** na *Nossa Senhora da Bigonha* a 25 de Março de 1602 (W 477).
Morreu no **rio de «Tchin-tcheou», no Fukien, em 1611**, a caminho do Japão (HS 43a, 50v
diz 1612). Não se conhece naturalidade. Dehergne distingue-o do irmão coadjutor Simão
Antunez (n. 1546, E. 1567, m. 1580 em Goa). A entrada em Coimbra — **Casa de Provação de
Coimbra, 1601** — foi estabelecida no projecto *Portugal no entry* (confiança alta).

**Fontes.** DEHERGNE, *Répertoire*, n.º 44, p. 53 — [doc 65, p. 53](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p53). Cotes: W 477; Pf. 125; HS 43a, 50v; DI VIII, 425. · Ficha do lugar de entrada: [`../portugal-no-entry/deh-simao-antunes.md`](../portugal-no-entry/deh-simao-antunes.md).

### 17 · 1606 — Simão da Cunha
**`deh-simao-da-cunha`** · E. Coimbra **13-I-1606** (Mestre em Artes) · n. Coimbra 1589 · † Macau 4-IX-1660

Natural de Coimbra, 1589; entrou a 13 de Janeiro de 1606, sendo Mestre em Artes. Embarcou
para as Índias a 16 de Abril de 1618 (W 647) e chegou a **Hangchow em 1624**; em 1629 no
**Fukien**. Em 1648 era **superior das residências de Kienning fou** e, durante **dez
anos, procurador da vice-província chinesa**. Em 1657 em **Yenping (Yen-p'ing), Fukien**;
**vice-provincial da China em 1657-1659**; a partir de 16 de Janeiro de 1659 **visitador
da China e do Japão**. Em 1659, a 22 de Abril, em Macau, e depois em **Pequim**; em 1660
atribui o **Kwangtung e o Kwangsi à província do Japão**. Professou a 2 de Dezembro de
1626 (fórmula não encontrada). Morreu em **Macau a 4 de Setembro de 1660**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 232, p. 107 — [doc 65, p. 107](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p107). Cotes: W 647; JS 134, 311v, 336; JS 25, 169, 179v, 293; JA 49-V-14 f. 152; Pf. 198; AHU ms 1659, f. 108.

### 18 · 1610 — Francisco Furtado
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 342, p. 141 — [doc 65, p. 141](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p141). Cotes: W 646; JS 134, 300, 303v; Lus. 44 II, 311v; 4, 263; Pf. 151; Streit V, n.º 2148.

### 19 · 1618 — Michel Trigault
**`deh-michel-trigault`** · E. Coimbra **9-I-1618** · n. Douai 1602 · † Cantão 30-IX-1667

Flamengo, natural de Douai («Belga, patria Duaco»), 1602; **entrou no Portugal a 9 de
Janeiro de 1618** (Lus. 44 II, 363) — o noviciado foi o de Coimbra. Embarcou a 3 de Abril
de 1629 no *Sacramento* (W 755) e chegou em 1630. A 3 de Outubro de 1630 partiu para
**Sian (Si-ngan fou, Chen-si)** e depois, «sine socio», para **Kiangchow (Chan-si)**
(1648); em 1660 em Kiangchow e em **T'ai-yuan fou**. **Preso em Kiangchow com Herdricht**,
conduzido a Pequim e **exilado a 7 de Março de 1665**; a 1 de Outubro de 1667 em **Cantão**.
Sacerdote antes de 1627; professou a 9 de Outubro de 1640 em Kiangchow. Morreu em **Cantão
a 30 de Setembro de 1667**. Era sobrinho do P. Nicolas Trigault.

**Fontes.** DEHERGNE, *Répertoire*, n.º 849, p. 311 — [doc 65, p. 311](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p311). Cotes: W 755; Lus. 44 II, 363, 438; 6, 6; JS 134, 312, 336v, 352; Pf. 211; BNB XXV-2 (1932), 639-641.

### 20 · 1625 — Gabriel de Magalhães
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 506, p. 199 — [doc 65, p. 199](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p199). Cotes: W 818; JS 134, 320 sq., 326; JS 124, 107, 147; JS 126, 129-152; Pf. 251; Buglio, *Abrégé* (1688), 371-385.

### 21 · 1629 — Matias da Maia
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 509, p. 200 — [doc 65, p. 200](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p200). Cotes: W 877; JS 48, 9-15, 48-81, 103; JS 25, 152; Lus. 7, 1; Pf. 284; Schütte, *MHJ* I, 1234.

### 22 · 1635 — Pedro Zuzarte †
**`deh-pedro-zuzarte`** · E. Coimbra **1635** · n. Loures (Lisboa) 1616 · † Lisboa 28-II-1688

Natural de Loures (diocese de Lisboa), 1616; entrou em 1635 (Lus. 44 II, 619: «Jusarte»).
Mestre em Artes, **reitor do colégio de Santa Fé**, **visitador da missão do Mogor** e
**reitor do colégio de Agra**. **Reitor do colégio de Macau em 1666**; estando em
**Cantão**, foi eleito **procurador da província do Japão** (catal. de 1673, em Zi-ka-wei);
nessa qualidade encontra-se em **Como (Itália), em Agosto de 1672**, onde recebe os últimos
votos do P. Alessandro Cicero, futuro bispo na China. Professou em Goa a 8 de Setembro de
1652. Morreu em **Lisboa a 28 de Fevereiro de 1688**. A sua presença chinesa documenta-se
por Macau (reitoria) e por Cantão (1672) — daí a marca †.

**Fontes.** DEHERGNE, *Répertoire*, n.º 918, p. 341 — [doc 65, p. 341](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p341). Cotes: W 927; Lus. 44 II, 619; 7, 68; Goa 25, 171v; JS 25, 183; Ital. 16, 51; HS 49, 216.

### 23 · 1636 — Feliciano Pacheco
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 601, p. 229 — [doc 65, p. 229](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p229). Cotes: W 914; Goa 25, 98; JA 49-V-14 f. 709v; JS 25, 293; 117, 210; Lus. 7, 228; Pf. 277.

### 24 · 1637 — Gonçalo de Oliveira †
**`deh-goncalo-de-oliveira`** · E. Coimbra **1637** · n. 1619 (?) · † Nanquim 26-VII-1657

Segundo Pfister, n. 1619 e entrou em 1637. Embarcou no *Capitaina* a 23 de Março de 1655
(W 988) e **chegou a Nanquim a 29 de Junho de 1657**; **morreu em Nanquim a 26 de Julho
de 1657**, conforme a anual de 1657 de Gabriel de Magalhães (HS 48, 54 faz dele um
«Gonsalvus di Oliveira» morto a 29 de Setembro de 1658 na China). Dehergne pergunta se
será o mesmo que um «Gondiçalus de Oliveira», n. Ouvém (Lisboa) 1623 e E. 1638 (Lus. 44
II, 646). A notícia é, pois, uma identificação em aberto; a presença chinesa reduz-se a
poucas semanas em Nanquim.

**Fontes.** DEHERGNE, *Répertoire*, n.º 595, p. 227 — [doc 65, p. 227](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p227). Cotes: W 988; JA 49-V-14 f. 150v; HS 48, 54; Lus. 44 II, 646; Pf. 305.

### 25 · 1638 — Manuel Jorge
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 420, p. 170 — [doc 65, p. 170](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p170). Cotes: W 915; Lus. 39, 75v; 7, 234; 8, 139; Pf. 276.

### 26 · 1640 — André Ferrão
**`deh-andre-ferrao`** · E. Coimbra **1640** · n. Ceia (Coimbra) c. 1625 · † Foochow 1661

Natural de Ceia (diocese de Coimbra), c. 1625; entrou em 1640 (Lus. 44 II, 646). Embarcou
a 4 de Abril de 1657 (W 1040) e chegou a **Macau a 29 de Janeiro de 1659**, onde assina a
anual da vice-província da China de 1656. Ainda em 1659 em **Hwaian (Houaingan fou),
Kiang-sou**. Professou em Macau a 16 de Fevereiro de 1659 (assina «Ferram»). Morreu em
**Foochow (Fou-tcheou fou, Fukien) em 1661**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 296, p. 127 — [doc 65, p. 127](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p127). Cotes: W 1040; Lus. 44 II, 646; 7, 261; Pf. 315.

### 27 · 1649 — José de Magalhães
**`deh-jose-de-magalhaes`** · E. Coimbra **1649** · n. Amarante (Braga) 1636 · † Macau 3-V-1683

Natural de Amarante (diocese de Braga), 1636; entrou em 1649 (JS 25, 171). Embarcou a
4 de Abril de 1657 no *S. Lourenço das Almas* (W 1020) e chegou a **Macau em 1659**; em
**Cantão em 1664** e em Macau em 1665-66, **destinado ao Hainan** (1665); no **Sião em
1671-1673**. Professou em Macau a 15 de Agosto de 1674. Morreu em **Macau a 3 de Maio de
1683**. Dehergne distingue-o do P. José de Magalhães morto no reino do Grão-Mogol em 1705.

**Fontes.** DEHERGNE, *Répertoire*, n.º 507, p. 200 — [doc 65, p. 200](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p200). Cotes: W 1020; Lus. 45, 180; 9, 78; JS 25, 171, 179; AHU ms 1659, f. 109; Pf. 368.

### 28 · 1655 — Manuel de Pereira
**`deh-manuel-de-pereira-ii`** · E. Coimbra **1655** · n. Lugar da Cruz 1637 · † Shanghai 18-V-1681

Natural do Lugar da Cruz, 1637; entrou em 1655 (Lus. 45, 181). Embarcou a 19 de Abril de
1658 (W 1049). Em 1663 «pertence a China, está em Goa acabando a Teologia» (JS 134,
346-347); em **Macau em 1667**; em **Shanghai em 1671 e 1673** (JS 25, 204v) — foi
**procurador**, diz-se em 1680. Sacerdote c. 1663; **professou a 2 de Fevereiro de 1679**
em Shanghai, «Xam hai in urbe Sinensi, in Ecclesia Societatis» — a «lao tié-tsu daong» de
Shanghai (BUA 1949, p. 325). Morreu em **Shanghai a 18 de Maio de 1681** (HS 49, 64 diz
29 de Maio). Dehergne distingue-o de outro Manuel Pereira, morto no colégio de Macau em
1715, talvez o n. Coimbra 1629, E. 1645.

**Fontes.** DEHERGNE, *Répertoire*, n.º 625, p. 238 — [doc 65, p. 238](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p238). Cotes: W 1049; JS 134, 346-347, 352, 365; JS 25, 204v; Lus. 9, 272; ARSI FG 722 n.º 7; Pf. 378. · Ficha do lugar de entrada: [`../portugal-no-entry/deh-manuel-de-pereira-ii.md`](../portugal-no-entry/deh-manuel-de-pereira-ii.md).

### 29 · 1659 — Simão Rodrigues
**`deh-simao-rodrigues`** · E. Coimbra **15-X-1659** · n. Évora 28-X-1645 · † Soochow 14/15-IV-1704

Natural de Évora, 28 de Outubro de 1645; entrou a 15 de Outubro de 1659. Embarcou a 15 de
Março de 1673 **com Intorcetta** (W 1150) e chegou a **Shanghai em 1674**. Em **Foochow
(Fukien) em 1677**; em 1678 **faz vir jesuítas espanhóis das Filipinas**; em **1679
chamado como astrónomo a Pequim**; em 1682 no **Fukien**; depois no **Kiangnan**: em 1684
em «Cham xo» (**Tch'ang-chou do Sou-tcheou fou**), em 1685 em **Tsungming (Tch'ong-ming)**,
em 1690 de novo em Tch'ang-chou e em 1700 em **Sou-tcheou fou**. Sacerdote antes de 1673,
professou em «Nân cham» (Kiangsi) a 2 de Fevereiro de 1682. Morreu em **Soochow a 14-15 de
Abril de 1704** (não em Outubro de 1704).

**Fontes.** DEHERGNE, *Répertoire*, n.º 719, p. 268 — [doc 65, p. 268](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p268). Cotes: W 1150; JS 134, 388, 397; Lus. 45, 319; 10, 120; SF VII, 1217; Pf. 386.

### 30 · 1661 — Tomé (Sancho) Pereira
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 627, p. 238 — [doc 65, p. 238](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p238). Cotes: W 1091; JS 134, 397, 405, 411; JS 199 I, 63; Lus. 10, 34, 37; Pf. 381; Sebes, *The Diary of Thomas Pereira* (1961).

### 31 · 1661 — José Monteiro
**`deh-jose-monteiro`** · E. Coimbra **17-XII-1661** · n. Lisboa 9-VIII-1646 · † Macau 31-XII-1720

Natural de Lisboa, 9 de Agosto de 1646; entrou em Coimbra a 17 de Dezembro de 1661.
Embarcou no *S. Pedro* a 19 de Abril de 1677 (W 1178) e estava na **China em Fevereiro de
1680** (votos em **Wuchang**, 15 de Agosto de 1680). Trabalhou no **Hou-kouang**, em
**Nanchang (Jiangxi) em 1683-1684** e em **Foochow (Fou-tcheou fou, Fukien) a 13 de
Setembro de 1692**; **vice-provincial da China (1698-1707)**; em **Cantão a 2 de Abril de
1707**; **vice-provincial do Japão (1714)** e **provincial do Japão (1720)**; partiu de
Macau a 12 de Setembro de 1717. Morreu em **Macau a 31 de Dezembro de 1720**. Deixou mais
de 50 cartas às *Lettres édifiantes*.

**Fontes.** DEHERGNE, *Répertoire*, n.º 563, p. 217 — [doc 65, p. 217](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p217). Cotes: W 1178; Lus. 10, 50, 51; JS 134, 437; JS 199 I, 65; Pf. 394. · Ficha do lugar de entrada: [`../portugal-no-entry/deh-jose-monteiro.md`](../portugal-no-entry/deh-jose-monteiro.md).

### 32 · 1669 — António da Silva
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 768, p. 286 — [doc 65, p. 286](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p286). Cotes: W 1333; JS 134, 380v, 388, 405v; JS 168, 352; JS 175, 79; JS 180, 23; Lus. 11, 46; Pf. 480; Streit VII, n.º 3946.

### 33 · 1673 — José Soares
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 796, p. 294 — [doc 65, p. 294](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p294). Cotes: W 1197; JS 199 I, 67, 323; SOCP Inform. lib. 166 vol. II, f. 390; Pf. 399.

### 34 · 1673 — Manuel Mendes
**`deh-manuel-mendes`** · E. Coimbra **15-III-1673** · n. Soure (Coimbra) 1-I-1656 · † Macau 1-I-1741

Natural de Soure (diocese de Coimbra), 1 de Janeiro de 1656; entrou em Coimbra a 15 de
Março de 1673 (JS 134, 397v). Embarcou a 4 de Abril de 1680 no *S. António* (W 1194) e
chegou à missão a 2 de Outubro de 1684. Em **Nanchang (Nan-tch'ang) de 1685 a 1691**;
depois no **Kiangnan e Shanghai** (1700, 1713); **vice-provincial da China (1714-1722)**;
em Shanghai em 1718 e 1721 (onde estava havia 30 anos). Em 1719 **exilado em Cantão**,
depois em **Macau**; em 1737 no **Seminário de Macau**. Professou em Kanchow a 15 de Agosto
de 1690. Morreu em **Macau a 1 de Janeiro de 1741** (e não em Dezembro de 1743).

**Fontes.** DEHERGNE, *Répertoire*, n.º 545, p. 212 — [doc 65, p. 212](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p212). Cotes: W 1194; JS 134, 397v, 405v, 434; JS 175, 79; JS 179, 59; Lus. 11, 163; AHU ms 1659, f. 113v; Pf. 398.

### 35 · 1677 — Francisco Pinto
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 642, p. 243 — [doc 65, p. 243](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p243). Cotes: W 1204; JS 134, 375, 375a, 388, 398; JS 25, 278; Lus. 46, 15; 11, 322; AHU ms 1659, f. 112v; Pf. 465.

### 36 · 1677 — Miguel do Amaral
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 33, p. 49 — [doc 65, p. 49](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p49). Cotes: W 1213, 1397a; JS 25, 246; JS 134, 375, 375a; JS 175, 256, 350; JS 178, 433; Lus. 47, 303; 48, 13; Pf. 462.

### 37 · 1678 — Joachim Calmes
**`deh-joachim-calmes`** · E. Coimbra **1678** · n. Hamburgo 1652 · † Hainan 9-X-1686

Alemão, natural de Hamburgo, 1652; **mercador protestante vindo a Lisboa, converteu-se e
entrou na Companhia em 1678 (em Portugal)** — Lus. 46, 60, onde aparece como «Kalmes».
Embarcou a 29 de Março de 1682 (W 1214) e chegou a **Macau em Agosto de 1684**; trabalhou
na **missão do Kwangtung** e em **1685 no Hainan**. Morreu na **ilha de Hainan a 9 de
Outubro de 1686** (não consta de HS). O seu túmulo está descrito em *Tassiyang kuo*,
Lisboa, t. 2 (1901), p. 736.

**Fontes.** DEHERGNE, *Répertoire*, n.º 130, p. 79 — [doc 65, p. 79](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p79). Cotes: W 1214; Lus. 46, 60; SF VI, 33, 900; JS 26, 40v; Pf. 397.

### 38 · 1678 — António Simões †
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 782, p. 289 — [doc 65, p. 289](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p289). Cotes: W 1221; Lus. 46, 73, 8v; Pf. 397. · Ficha do lugar de entrada: [`../portugal-no-entry/deh-antonio-simoes-i.md`](../portugal-no-entry/deh-antonio-simoes-i.md).

### 39 · 1678 — Manuel Osório
**`deh-manuel-osorio-i`** · E. Coimbra **15-II-1678** · n. Lamego 5-III-1663 · † Macau 14-VIII-1710

Natural de Lamego, 5 de Março de 1663 (não de Carapito, como diz JS 134, 398); entrou em
Coimbra a 15 de Fevereiro de 1678. Embarcou **não sacerdote** em 1685 (W 1240) e chegou a
**Macau em 1691**; em **Pequim em 1692**; em **1700 destinado a «Cancheu do Kiangsi»
(Kanchow)**. Em **1704 reitor do colégio de Macau** e **vice-provincial do Japão
(1704-1705)**, por o provincial, Miguel do Amaral, ter sido nomeado visitador de Goa; em
**1705 procurador da província do Japão em Macau**. Professou em Pequim («in Ecclesia B.M.V.
a Nativitate») a 15 de Agosto de 1695. Morreu em **Macau a 14 de Agosto de 1710**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 600, p. 228 — [doc 65, p. 228](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p228). Cotes: W 1240; JS 134, 398; JS 172, 2; JS 25, 256v; Lus. 46, 60; 11, 318; AHU ms 1659, f. 111v; Pf. 464.

### 40 · 1681 — Inácio Lopes †
**`deh-inacio-lopes`** · E. Coimbra **1681** · n. Braga 21-XII-1662 · † ?

Natural de Braga, 21 de Dezembro de 1662; entrou em 1681 (Lus. 46, 127). Em **1693 estava
no primeiro ano de Teologia em Coimbra**. Embarcou em **1694, já sacerdote** (W 1336), e
«solvit in Indiam ad provinciam Sinensem» (JS 134, 378v). **Não figura no catálogo da
China de 1697** (JS 134, 380), nem se conhece a data da morte. A presença chinesa fica
numa única indicação de destino — daí a marca †.

**Fontes.** DEHERGNE, *Répertoire*, n.º 489, p. 193 — [doc 65, p. 193](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p193). Cotes: W 1336; Lus. 46, 127; JS 134, 378v, 380.

### 41 · 1681 — Francisco da Silva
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 773, p. 287 — [doc 65, p. 287](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p287). Cotes: Lus. 46, 62, 126v; JS 25, 246v; 26, 55, 134; Pf. 465.

### 42 · 1681 — António de Barros
**`deh-antonio-de-barros`** · E. Coimbra **12-VI-1681** · n. Arcos de Valdevez (Braga) 21-X-1664 · † rio Âncora 2-I-1708

Natural de Arcos de Valdevez (diocese de Braga), 21 de Outubro de 1664; entrou em Coimbra
a 12 de Junho de 1681 (JS 134, 398v; Lus. 46, 127). Embarcou em **1694** (W 1335) e chegou
a **Goa em 1694**; em **Pequim em Outubro de 1697**; em **1700 em Sian (Si-ngan fou)**; em
**Julho de 1701 em Pequim**. **K'ang-hi envia-o a Roma**: deixa Pequim a 17 de Outubro de
1706 e Cantão a 4 de Janeiro de 1707. Professou em Pequim a 3 de Dezembro de 1701. Morreu
a **2 de Janeiro de 1708** (ou 20 de Janeiro), **num naufrágio à entrada do rio Âncora,
em Caminha**, em frente da sua terra (Franco, *Synopsis*, p. 431).

**Fontes.** DEHERGNE, *Répertoire*, n.º 81, p. 63 — [doc 65, p. 63](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p63). Cotes: W 1335; Lus. 46, 127; 12, 127; JS 134, 398v; JS 170, 326; Goa 27, 110; SF V, 518; VI, 678; Pf. 485.

### 43 · 1681 — João Baptista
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 71, p. 61 — [doc 65, p. 61](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p61). Cotes: W 1331; Lus. 46, 347; JS 134, 399, 406, 412; JS 25, 271v; Pf. 477; RBS 299.

### 44 · 1682 — Manuel da Mata
**`deh-manuel-da-mata`** · E. Coimbra **4-II-1682** · n. Lisboa 10-X-1667 · † Macau 25-VIII-1724

Natural de Lisboa, 10 de Outubro de 1667; entrou em Coimbra a 4 de Fevereiro de 1682
(Lus. 46, 127v; e não em 1683, como diz JS 134, 399). **Embarcou para a China em 1694**
(W 1330) e chegou a **Macau em Outubro de 1697**; em **Shanghai em 1698** e em **1700 em
Changshu (Tch'ang-chou) e Shanghai**; depois em **Nanquim**; **exilado em Cantão a 2 de
Abril de 1707** e depois em Macau; em 1721-1722, da vice-província da China mas residente
na província do Japão (em Macau). Sacerdote antes de 1694 e professou em «Chinkiam»
(Tchen-kiang) a 20 de Fevereiro de 1701. Morreu a **25 de Agosto de 1724**, sepultado no
dia seguinte em Macau.

**Fontes.** DEHERGNE, *Répertoire*, n.º 529, p. 207 — [doc 65, p. 207](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p207). Cotes: W 1330; Lus. 46, 127v; 12, 133; JS 134, 378v, 388v, 399; JS 25, 277v; JS 177, 471; AHU ms 1659, f. 112; Pf. 490.

### 45 · 1684 — António Lopes, júnior †
**`deh-antonio-lopes-junior`** · E. Coimbra **25-XII-1684** · n. Coimbra V-1669 (bapt. 12-V-1669) · † Macau 10-IV-1699

Natural de Coimbra, nascido em Maio de 1669 (baptizado a 12 de Maio, segundo Lus. 46,
129v); entrou em Coimbra a 25 de Dezembro de 1684 (Lus. 46, 129v). **Embarcou em 1695 para
a China** (W 1346) e chegou em **1696** (JS 134, 378v). Sacerdote em 1696. Morreu em
**Macau a 10 de Abril de 1699** — a presença chinesa é apenas a chegada e a estadia em
Macau, sem lugar nomeado no continente.

**Fontes.** DEHERGNE, *Répertoire*, n.º 485, p. 192 — [doc 65, p. 192](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p192). Cotes: W 1346; Lus. 46, 129v; JS 134, 378v; HS 49, 24v; 50, 58; AHU ms 1659, f. 110v; Pf. 482.

### 46 · 1686 — Leonardo Teixeira †
**`deh-leonardo-teixeira`** · E. Coimbra **3-III-1686** · n. Chaves 1670 · † ?

Natural de Chaves, 1670 («Lusitanus Transmontanus», JS 25, 236v); entrou em Coimbra a 3 de
Março de 1686. Embarcou **não sacerdote** a 8 de Abril de 1690 (W 1281). O **catálogo do
Japão diz que partiu na missão da China em 1696** (JS 25, 233v); em **1697 estava no Sião**,
onde em 1699 se torna **superior**. **Saiu da Companhia** (JS 19, 190, carta de 1704).
A presença chinesa reduz-se à partida «de China» em 1696 — daí a marca †.

**Fontes.** DEHERGNE, *Répertoire*, n.º 836, p. 305 — [doc 65, p. 305](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p305). Cotes: W 1281; JS 25, 233v, 236v; JS 19, 190; M 851, 299; AHSI 22 (1953), 202; Pf. 484.

### 47 · 1692 — António de Magalhães
**`deh-antonio-de-magalhaes`** · E. Coimbra **19-X-1692** · n. Cortiços (Viseu) 1677 · † Pequim 24-III-1735

Natural de Cortiços (diocese de Viseu), 1677; entrou em Coimbra a 19 de Outubro de 1692.
Embarcou **não sacerdote** em 1696 (W 1363). Em **1700 no Afeganistão**; na **China em
1705**; em **Pequim em 1716**; **embaixador em Portugal, 1721-1725**; embarcou de novo para
a China em **1725** (W 1686a) e **voltou a Pequim a 19 de Novembro de 1726**, com o
embaixador português Metello, sendo recebido por Yong-tcheng a 24 de Novembro. Sacerdote
c. 1705, em Macau (JS 134, 413v); professou em «Xamhai» (Shanghai) a 2 de Fevereiro de
1711. Morreu em **Pequim a 24 de Março de 1735**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 504, p. 199 — [doc 65, p. 199](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p199). Cotes: W 1363, 1686a; Lus. 13, 153; JS 134, 413v; JS 180, 230v; JS 199 I, 285v; Pf. 610; Heras, *The Jesuits in Afghanistan* (1935).

### 48 · 1693 — Antão Dantas
**`deh-antao-dantas`** · E. Coimbra **III-1693** (10/16-III ou 21-X) · n. Porto 2-XI-1674 · † Goa 22-V-1721

Natural do Porto, 2 de Novembro de 1674; entrou em Coimbra em Março de 1693 (Lus. 58 II,
559; JS 134 dá 10/16 de Março, JS 26 e outra série 21 de Outubro). **Embarcou como noviço
em 1694** (W 1338) e **chegou à missão da China em Outubro de 1699, ao Kwangtung** (JS 25,
257). Em **1705 em Macau**; em **1707 em Manila**; em **1712 em Macau**; em **1715 «Goam
rediit ubi incorporandus»**, passando à província de Goa (JS 177, 472). Professou em Macau
a 15 de Agosto de 1711. Morreu em **Goa a 22 de Maio de 1721**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 235, p. 108 — [doc 65, p. 108](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p108). Cotes: W 1338; Lus. 58 II, 559; 13, 151; JS 134, 378v, 407v, 413; JS 25, 257; JS 177, 472; Pf. 537.

### 49 · 1693 — Manuel Ribeiro, sénior
**`deh-manuel-ribeiro-senior`** · E. Coimbra **30-X-1693** · n. Évora 1676 · † depois de 1734

Natural de Évora, 1676; entrou em Coimbra a 30 de Outubro de 1693 (Goa 27, 129v). Embarcou
**não sacerdote em 1695** (W 1353) **ou 1696** (W 1362) para a China; em 1695 era **noviço
em Goa** e em **1697 estava em Macau**. Em **1711 no Hainan**; em **1712 em «Lui-cheu»
(Lui-tcheou)**; em **1717 em Cantão**; em **1720 em Lui-tcheou e Hainan** (JS 178, 380v).
Segundo JS 134, 434, **«fecit missionem in Sinis ab anno 1708 ad 1731»**, e em **1734 era
ainda missionário na China**. Sacerdote a 28 de Dezembro de 1696 na província de Goa (Goa
27, 119b). Morreu depois de 1734. Dehergne pergunta se será o missionário de «Lui-cheu»
que em 1724 assina ou é chamado **Miguel Ribeyro** (AN: K 1375 n.º 177).

**Fontes.** DEHERGNE, *Répertoire*, n.º 679, p. 255 — [doc 65, p. 255](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p255). Cotes: W 1353, 1362; JS 134, 434; JS 178, 380v; JS 25, 267v; Goa 27, 119b, 129v; Pf. 490.

### 50 · 1694 — Matias Rodrigues †
**`deh-matias-rodrigues`** · E. Coimbra **30-I-1694** · n. Coimbra 1675 · † ?

Natural de Coimbra, 1675; entrou a 30 de Janeiro de 1694 (JS 134, 383). **Embarcou não
sacerdote para a China em 1695** (W 1354) e **chegou à China, noviço, em 1695** (JS 134,
378v). **Já não consta do catálogo de 1702**; em 1699 estudava Teologia moral. Goa 25, 364
dá-lhe outra naturalidade — Espinhel, 1677. A presença chinesa é a chegada (1695) e uma
estadia genérica «China» em 1702, sem lugar nomeado: daí a marca †.

**Fontes.** DEHERGNE, *Répertoire*, n.º 713, p. 267 — [doc 65, p. 267](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p267). Cotes: W 1354; Lus. 58 II; Goa 25, 364; JS 134, 378v, 383; Pf. 485.

### 51 · 1694 — José Simões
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 787, p. 291 — [doc 65, p. 291](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p291). Cotes: JS 134, 413v, 434, 435, 438; JS 175, 79; JS 25, 277v; Lus. 13, 130, 425; SF VI, 629; VII, 1233; Pf. 611.

### 52 · 1699 — António de Melo
**`deh-antonio-de-melo`** · E. Coimbra **24-IV-1699** · n. Montemor-o-Velho (Coimbra) 3-VIII-1681 · † depois de 1752

Natural de Montemor-o-Velho (diocese de Coimbra), 3 de Agosto de 1681; **entrou em Coimbra
a 24 de Abril de 1699, para as missões** (Lus. 47, 16). Embarcou a 1 de Abril de 1715 no
*S. Francisco Xavier* (W 1589). Em **1723 no Tonquim, durante a perseguição** (JS 179,
249); em **1724 no Hainan**, onde presta juramento (AN: K 1375 n.º 77) e de onde escreve a
23 de Novembro (JS 179, 396), **sendo expulso em 1725**; depois no **Sião e no Tonquim**;
reclamado pela Propaganda (SOCP 1745, 108). Professou em Kẻ Sặt a 3 de Dezembro de 1719.
Morreu **depois de 1752** (JS 26, 47).

**Fontes.** DEHERGNE, *Répertoire*, n.º 539, p. 210 — [doc 65, p. 210](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p210). Cotes: W 1589; Lus. 47, 16; 14, 93; JS 179, 249, 396; JS 26, 47; AN K 1375 n.º 77; SOCP 1745, 108; Pf. 657.

### 53 · 1704 — Luís de Caldas
**`deh-luis-de-caldas`** · E. Coimbra **24-XII-1704** · n. Valadares (Braga) 20-XI-1689 · † ?

Natural de Valadares (diocese de Braga), 20 de Novembro de 1689; entrou a 24 de Dezembro de
1704 (Lus. 47, 133; Goa 26, 135v diz 24 de Dezembro de 1705). Embarcou a 12 de Abril de
1714 (W 1581). Em **1720 em Kanchow (Kiangsi)**, mas a **24 de Maio de 1721 chegou a
Cantão**, **chamado pelo visitador por ter entrado sem o *piao*** (JS 199 II, 513v); em
**1722 nas Índias**. Não consta do catálogo de Goa de 1725. Dehergne distingue-o de um
Aloísio Gonzaga Caldas (n. Lisboa 1736). A presença chinesa reduz-se a Kanchow (1720) e a
Cantão (1721): daí a marca † enquanto a data de morte é desconhecida.

**Fontes.** DEHERGNE, *Répertoire*, n.º 128, p. 79 — [doc 65, p. 79](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p79). Cotes: W 1581; Lus. 47, 133; Goa 26, 135v; JS 199 II, 513v; M 443, 677; AHU ms 1659, f. 22v; Pf. 664.

### 54 · 1704 — Manuel Pinto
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 647, p. 244 — [doc 65, p. 244](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p244). Cotes: W 1600; Lus. 47, 133; 14, 224; JS 134, 434, 435; JS 172, 25; AHU ms 1659, f. 114; Pf. 643, 663. · Ficha do lugar de entrada: [`../portugal-no-entry/deh-manuel-pinto-iii.md`](../portugal-no-entry/deh-manuel-pinto-iii.md).

### 55 · 1707 — Caetano Lopes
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 486, p. 193 — [doc 65, p. 193](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p193). Cotes: W 1601, 1809a; Lus. 47, 126; 14, 247; JS 25, 273, 278; JS 179, 388; JS 180, 143; JS 194 II, 259; JS 25, 287; BN: O2 n.º 441; Streit VII, n.º 3917; Pf. 652.

### 56 · 1710 — Francisco Alberto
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

**Fontes.** DEHERGNE, *Répertoire*, n.º 12, p. 43 — [doc 65, p. 43](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p43). Cotes: W 1621; JS 25, 281v; JS 134, 434; Lus. 15, 4; JA 49-V-28 f. 327v; Schütte, 299; Pf. 657. · Ficha do lugar de entrada: [`../portugal-no-entry/deh-francisco-alberto.md`](../portugal-no-entry/deh-francisco-alberto.md).

### 57 · 1712 — Agostinho de Barros †
**`deh-agostinho-de-barros`** · E. Coimbra **12-II-1712** · n. Arcos de Valdevez (Braga) 2-IX-1694 · † Cochinchina 19-II-1736

Natural de Arcos de Valdevez (diocese de Braga), 2 de Setembro de 1694; entrou a 12 de
Fevereiro de 1712 (Lus. 47, 306). **Embarcou para a China a 4 de Abril de 1730** (W 1752);
Lus. 48, 199 chama-lhe **«superior omnis missionis»** (da China); chegou em **1732**
(M 443, 678). Morreu a **19 de Fevereiro de 1736 na Cochinchina**, da província do Japão
(JS 53a, 16v). Desconhecido de Pfister. A presença chinesa é uma estadia genérica «China»
em 1732 — daí a marca †.

**Fontes.** DEHERGNE, *Répertoire*, n.º 80, p. 63 — [doc 65, p. 63](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p63). Cotes: W 1752; Lus. 47, 306; 48, 199; M 443, 678; JS 53a, 16v.

### 58 · 1712 — José de Sousa †
**`deh-jose-de-sousa`** · E. Coimbra **26-II-1712** · n. Murça (Braga) 1696 · † Cochinchina 13-IX-1733

Natural de **Murça** (diocese de Braga), 1696 — a naturalidade foi corrigida no projecto:
Dehergne escrevia «Múrcia, d. de Braga», e o registo dos entrantes da província (BNP,
Pombalina 231, ano 1712, n.º 532, ed. de 1911, p. 16) diz «José de Souza | Murça (Braga) |
… | Coimbra | 26 fev. | Schol.». **Entrou no Noviciado de Coimbra a 26 de Fevereiro de
1712** (confiança alta). **Chegou à China em 1726** (M 443, 677); professou os 4 votos em
Macau a 18 de Janeiro de 1733 e **morreu a 13 de Setembro de 1733 na Cochinchina**, embora
marcado da vice-província da China (HS 52, 144; 53a, 6). A presença chinesa é um único
registo, «China, 1726», sem lugar nomeado: daí a marca †.

**Fontes.** DEHERGNE, *Répertoire*, n.º 808, p. 296 — [doc 65, p. 296](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p296). Cotes: M 443, 677; Lus. 15, 146; Lus. 47, 192; HS 52, 144; 53a, 6; BNP Pombalina 231, p. 16, n.º 532. · Ficha do lugar de entrada: [`../portugal-no-entry/deh-jose-de-sousa.md`](../portugal-no-entry/deh-jose-de-sousa.md).

### 59 · 1712 — Policarpo de Sousa
**`deh-policarpo-de-sousa`** · E. Coimbra **31-X-1712** · n. Coimbra 26-I-1697 · † Pequim 26-V-1757

Natural de Coimbra, 26 de Janeiro de 1697; entrou a 31 de Outubro de 1712 (JS 134, 435).
**Embarcou para a China em 1725** (W 1689), **com a embaixada portuguesa de D. Alexandre
Metello**; **chegou em 1725 a Nanquim** e em **1726 foi chamado a Pequim como procurador**
(JS 180, 276v). A **17 de Dezembro de 1740 foi nomeado bispo de Pequim** (confirmado a
19 de Dezembro; breves de Bento XIV de 21-XII-1740 e 19-XII-1744), **sagrado em Macau a
3 de Novembro de 1743**. Professou em Pequim a 8 de Dezembro de 1732. Morreu em **Pequim a
26 de Maio de 1757**. A sua biblioteca está descrita no catálogo do Pé-t'ang de Verhaeren
(1949).

**Fontes.** DEHERGNE, *Répertoire*, n.º 811, p. 297 — [doc 65, p. 297](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p297). Cotes: W 1689; JS 134, 435; JS 180, 276v; Lus. 15, 120; Lus. 47, 191v; M 306, 134; Streit VII, 3263, 3314; Pf. 701; Verhaeren, *Catalogue de la Bibliothèque du Pé-t'ang* (1949). · Ficha do lugar de entrada: [`../portugal-no-entry/deh-policarpo-de-sousa.md`](../portugal-no-entry/deh-policarpo-de-sousa.md).

### 60 · 1724 — Manuel de Carvalho †
**`deh-manuel-de-carvalho`** · E. Coimbra **2-IV-1724** · n. Porto de Mós (Leiria) 14-I-1710 · † Urbania (Itália) 23-III-1787

Natural de Porto de Mós (diocese de Leiria; outros dizem de Lisboa), 14 de Janeiro de 1710;
entrou a 2 de Abril de 1724 (Lus. 47, 309; 48, 20v). **Embarcou para o Japão em 1732**
(W 1800) e foi **missionário no Tonquim de 1736 a 1750**; depois **passa à China** (Lus. 49,
59 n.º 844; Lus. 49, f. 79, 94v, 109v). **Capturado em Macau a 5 de Julho de 1762**,
**preso no forte de S. Julião a 19 de Outubro de 1764** e **deportado para a Itália a 9 de
Julho de 1767**; estaria em 1775 em Rifinella e é, sem dúvida, o mesmo que morre a 23 de
Março de 1787 em **Urbania, Itália** (Lus. 40, 79v). Professou em Làngòi (Tonquim) a 12 de
Novembro de 1741 (c. spir.). A passagem à China não tem lugar nomeado — daí a marca †.

**Fontes.** DEHERGNE, *Répertoire*, n.º 150, p. 85 — [doc 65, p. 85](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p85). Cotes: W 1800; Lus. 47, 309; 48, 20v; 49, 59 n.º 844, f. 79, 94v, 109v; 24, 206; Lus. 40, 79v; Pf. 981.

### 61 · 1725 — António Gomes
**`deh-antonio-gomes`** · E. Coimbra **28-V-1725** · n. Quintela da Lapa 1706 · † Pequim 20-IV-1751

Natural de Quintela da Lapa, 1706; entrou em Coimbra a 28 de Maio de 1725 (Goa 26, 209v).
**Embarcou em Goa em 1727, sendo noviço** (W 1709), e foi missionário em **Diu e Salsete**.
**Chegou à China em 1742** (M 443, 678); em **1744 em Pequim, como cirurgião**; em **1746
missionário no Kiangnan** (M 444, 238); **vice-provincial da China em 1748-1751**. Sacerdote
c. 1733, professou em Goa a 8 de Setembro de 1742. Morreu a **20 de Abril de 1751 em
Pequim**.

**Fontes.** DEHERGNE, *Répertoire*, n.º 370, p. 150 — [doc 65, p. 150](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p150). Cotes: W 1709; Goa 26, 209v; M 443, 678; M 444, 238; Lus. 16, 47; HS 53a, 72; Planchet, 196; Pf. 812.

### 62 · 1736 — Manuel da Motta †
**`deh-manuel-da-motta`** · E. Coimbra **19-V-1736** (Mestre em Artes) · n. Braga 20-VII-1720 · † Hou-nan 1782

Natural de Braga, 20 de Julho de 1720 (Lus. 48, 149), Mestre em Artes; entrou a 19 de Maio
de 1736 (Lus. 48, 214). **Embarcou não sacerdote para a China em 1748** (W 1941) — o seu
nome aparece riscado nos catálogos de Lus. 48, 214 e 361 para 1748. Em **1754 na China
central**; em **1757 no Hou-nan** (SOCP 55, 1765, 355); em **1765 tem 82 cristandades
dispersas pelo Hou-kouang**, «plerumque» pouco numerosas. Professou a 13 de Dezembro de
1767 («Emanuel da Motta, U cham fu, Hu Kuam», Hisp. 34, 476). Morreu em **1782, no
Hou-nan**. Não confundir com o P. Manuel da Matta (n.º 529).

**Fontes.** DEHERGNE, *Répertoire*, n.º 575, p. 221 — [doc 65, p. 221](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p221). Cotes: W 1941; Lus. 48, 149, 214, 361; SOCP 55 (1765), 355; Hisp. 34, 476; Pf. 835.

### 63 · 1742 — Inácio Pires
**`deh-inacio-pires`** · E. Coimbra **27-IV-1742** · n. Meãs do Campo (Coimbra) 4-VII-1724 · † depois de 1776

Natural de Meãs do Campo (diocese de Coimbra), 4 de Julho de 1724; entrou em Coimbra a
27 de Abril de 1742. **Embarcou para a China em 1750** (W 1989) e **chegou em 1753**
(JS 134, 446); em **1755 no Fukien**, depois no **Kiang-nan**; **preso em Song-kiang fou a
23 de Outubro de 1765** (Krahl, 117). Sacerdote entre 1743 e 1750; professou «in pago Inxam
civitatis Nancham» (Kiangsi) a 2 de Março de 1760. Morreu **depois de 1776** (Krahl, 220).

**Fontes.** DEHERGNE, *Répertoire*, n.º 651, p. 245 — [doc 65, p. 245](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p245). Cotes: W 1989; Lus. 49, 57v; 17, 356; JS 134, 446; Krahl, 117, 220; Pf. 870.

---

## Apêndice A — os entrados em Coimbra só com Macau (25)

Presença documentada em Macau (porto, colégio, seminário, procuradoria), sem lugar
no continente. Ordenados pela entrada em Coimbra.

| Nome | E. | Macau (datas) | Função na missão | Morte | Notícia |
|---|---|---|---|---|---|
| Gonçalo Álvares (`deh-goncalo-alvares`) | 1549 | 1572 | Visitador das Índias e do Japão | [A caminho do Japão] 07-1573 | [p. 48](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p48) |
| João Rodrigues de Sainan (`deh-joao-rodrigues-de-sainan`) | 1555 | 1616 | — | — | [p. 264](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p264) |
| Pedro Martins (`deh-pedro-martins`) | 1556 | 08-1593–03-1597 | — | [No mar, a caminho de Malaca] 13-02-1598 | [p. 206](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p206) |
| Lourenço Mexia (`deh-lourenco-mexia`) | 1560 | 7-07-1579–1588 | Superior da residência de Macau; Analista das missões da China e do Japão | Macau 1599 | [p. 214](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p214) |
| Francisco Vieira (`deh-francisco-vieira`) | 1574 | 05-1616–5-11-1619 | Visitador do Japão e da China | Macau (colégio) 21-12-1619 | [p. 329](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p329) |
| Manuel Gaspar (`deh-manuel-gaspar`) | 1575 | 15-01-1603–10-02-1611 | Procurador da China e do Japão | — | [p. 144](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p144) |
| João Rodrigues Girão (`deh-joao-rodrigues-girao`) | 1576 | 1614–1627 | — | Macau 15-10-1629 | [p. 265](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p265) |
| Diogo Correia Valente (`deh-diogo-correia-valente`) | 1584 | 11-1619 | — | Macau 28-10-1633 | [p. 98](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p98) |
| Jerónimo Rodrigues, sénior (`deh-jeronimo-rodrigues-senior`) | 1585 | — | Vice-provincial do Japão; Visitador do Japão e da China | Macau 5-07-1628 | [p. 264](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p264) |
| Francisco Pacheco (`deh-francisco-pacheco`) | 1586 | 11-1614 | Reitor do Colégio de Macau; Provincial do Japão | Nagasaki 20-06-1626 | [p. 229](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p229) |
| Sebastião Vieira (`deh-sebastiao-vieira`) | 1591 | 1604–02-1624 | Secretário da Congregação Provincial do Japão; Vice-provincial do Japão | Edo 6-06-1634 | [p. 330](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p330) |
| Gaspar do Amaral (`deh-gaspar-do-amaral`) | 1608 | 1640–1645 | Vice-provincial do Japão | [Perto de Hainan] 26-02-1646 | [p. 49](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p49) |
| Sebastião da Maia (`deh-sebastiao-da-maia`) | 1611 | — | Provincial do Japão; Visitador do Japão e da China | Macau 16-06-1664 | [p. 201](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p201) |
| João Cabral (`deh-joao-cabral`) | 1615 | 2-11-1647–1652 | Vice-Provincial do Japão; Reitor do colégio de Macau | Goa 4-07-1669 | [p. 79](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p79) |
| João Cardoso (`deh-joao-cardoso`) | 1634 | 1669 | Provincial do Japão | [No mar, perto da Cochinchina] 09-1676 | [p. 82](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p82) |
| Gonçalo da Fonseca (`deh-goncalo-da-fonseca`) | 1634 | 1657–1660 | Procurador da Vice-província da China | Macau 7-10-1662 | [p. 134](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p134) |
| Adriano Pestana (`deh-adriano-pestana`) | 1635 | 1648–1654 | — | — | [p. 240](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p240) |
| Luís Pinheiro (`deh-luis-pinheiro`) | 1645 | 2-12-1654 | — | ? 1659 | [p. 242](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p242) |
| André Carneiro (`deh-andre-carneiro`) | 1664 | 1696 | — | Goa 12-06-1709 | [p. 83](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p83) |
| Manuel de Sá (`deh-manuel-de-sa`) | 1675 | 18-07-1694–04-1710 | — | Lisboa 22-04-1728 | [p. 274](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p274) |
| Estanislau Machado (`deh-estanislau-machado`) | 1681 | 1717–1718 | Provincial do Japão | Tonquim 20-07-1729 | [p. 197](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p197) |
| Francisco Moreira (`deh-francisco-moreira`) | 1704 | 31-08-1716 | — | Japão 25-04-1739 | [p. 219](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p219) |
| Francisco de Lima (`deh-francisco-de-lima`) | 1704 | 31-08-1716 | — | — | [p. 190](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p190) |
| José Montanha (`deh-jose-montanha-ii`) | 1721 | 5-11-1742–1748 | Provincial do Japão | Castel Gandolfo 10-10-1764 | [p. 216](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p216) |
| João de Lemos (`deh-joao-de-lemos`) | 1726 | 1737 | — | — | [p. 187](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p187) |

---

## Apêndice B — entrados em Coimbra sem presença na China (26)

Ficaram na Índia ou no Japão, morreram na viagem, ou não chegaram a sair da Europa.

| Nome | E. | Onde | Morte | Notícia |
|---|---|---|---|---|
| Tibúrcio de Quadros (`deh-tiburcio-de-quadros`) | 1544 | Malaca; Cochim | Goa 21-11-1572 | [p. 250](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p250) |
| Nicolau Pimenta (`deh-nicolau-pimenta`) | 1562 | Goa | Goa (Colégio Novo) 6-03-1613 | [p. 241](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p241) |
| Mateus de Couros (`deh-mateus-de-couros`) | 1583 | — | Japão 12-07-1632 | [p. 105](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p105) |
| Francisco Lopes (`deh-francisco-lopes`) | 1590 | — | — | [p. 193](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p193) |
| Sebastião Fernandes (`deh-sebastiao-fernandes`) | 1591 | — | Japão 30-10-1607 | [p. 127](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p127) |
| Francisco Roiz (`deh-francisco-roiz`) | 1594 | — | [No mar] 09-1706 | [p. 264](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p264) |
| António de Andrade (`deh-antonio-de-andrade`) | 1596 | Índia; Agra; Tibete | Goa 19-03-1634 | [p. 52](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p52) |
| Mateus Gago (`deh-mateus-gago`) | 1608 | — | [A caminho de Macau] 1634 | [p. 142](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p142) |
| Álvaro Cabral (`deh-alvaro-cabral`) | 1611 | — | — | [p. 78](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p78) |
| Matias de Sousa (`deh-matias-de-sousa`) | 1611 | Goa; Baçaim; Europa | Lisboa 1-06-1647 | [p. 297](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p297) |
| João Ferreira (`deh-joao-ferreira`) | 1614 | — | — | [p. 130](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p130) |
| António Veloso (`deh-antonio-veloso`) | 1615 | Cochim; Roma | [No mar, a caminho da Índia] 12-07-1657 | [p. 325](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p325) |
| João Couceiro (`deh-joao-couceiro`) | 1649 | Goa | Goa 1660 | [p. 104](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p104) |
| Afonso Aires (`deh-afonso-aires`) | 1649 | — | [No mar, depois do Cabo da Boa Esperança] 1657 | [p. 43](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p43) |
| António Preto (`deh-antonio-preto`) | 1650 | Goa | Goa 13-10-1660 | [p. 249](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p249) |
| João de Figueiredo (`deh-joao-de-figueiredo`) | 1650 | Goa | Goa 28-11-1673 | [p. 131](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p131) |
| Amador Fernandes (`deh-amador-fernandes`) | 1651 | Goa | [No mar, a caminho da China] | [p. 125](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p125) |
| João da Silva (`deh-joao-da-silva`) | 1668 | — | — | [p. 288](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p288) |
| Manuel Carvalho (`deh-manuel-carvalho-ii`) | 1678 | — | — | [p. 85](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p85) |
| Estêvão Collasco (`deh-estevao-collasco`) | 1692 | Goa (Colégio) | — | [p. 97](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p97) |
| Fernando Pereira (`deh-fernando-pereira`) | 1721 | — | Tonquim 24-03-1762 | [p. 236](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p236) |
| Bento Monteiro (`deh-bento-monteiro`) | 1732 | — | 1753 | [p. 217](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p217) |
| Paulo de Campos (`deh-paulo-de-campos`) | 1737 | — | Tonquim 1-11-1769 | [p. 80](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p80) |
| Luís de Carvalho (`deh-luis-de-carvalho-i`) | 1744 | — | — | [p. 84](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p84) |
| António Rodrigues (`deh-antonio-rodrigues-ii`) | 1618 (ou 1624) | Coimbra (1633) | Goa 29-04-1665 | [p. 263](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p263) |
| Pedro de Francisco (`deh-pedro-de-francisco`) | ? | Roma; Lisboa | ? 8-08-1615 | [p. 139](http://127.0.0.1:8765/doc/reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800/p139) |

**Nota sobre Manuel de Sá** (linha de 1675 no apêndice A): a única indicação continental
é um atributo `partida/Pequim/1694`; mas a notícia diz expressamente que, chegado a Macau
a 18-VII-1694 como sócio do P. Spinola, **«empêché d'aller à Pékin, il retourne à Goa»**.
Não esteve, pois, em Pequim — fica no apêndice A, com Macau (1694 e 1710).

---

## 6. Fontes do arquivo (pha view)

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

**Abreviaturas das cotes** (as que Dehergne usa nas notícias): **Lus.** = ARSI,
*Lusitania*; **JS** = ARSI, *Jap. Sin.*; **Goa** = ARSI, *Goa*; **DI** = *Documenta
Indica*; **W** = Wicki, *Liste*; **Pf.** = Pfister, *Notices biographiques et
bibliographiques sur les jésuites de l'ancienne mission de Chine*; **HS** = *Historia
Societatis Iesu*; **SF** = *Sinica Franciscana*; **JA** = ARSI, *Jap. Sin.* (série de
letters); **RBS** = Referências bibliográficas de Streit, *Bibliotheca Missionum*.

## 7. Reproduzir

- Script: [`build_coimbra_china.py`](build_coimbra_china.py) — reconstrói a lista (população,
  presença na China, páginas das notícias) a partir da base e dos `.cli`; imprime as
  tabelas de apoio. As biografias foram redigidas a partir das notícias (atributo
  `dehergne/obs`) e dos atributos estruturados, e não são geradas pelo script.
- Para reabrir o visualizador: `pha serve` (porta 8765) na raiz do arquivo.
- Fichas de lugar de entrada: `../portugal-no-entry/` (notas `deh-<id>.md`).
- Nota irmã, que alarga este recorte a todas as casas de Portugal (131 casos):
  [`../portugal-china/portugal-china.md`](../portugal-china/portugal-china.md).
- Lista irmã (todos os portugueses na China): `../portugal-china/` — 246 residentes,
  dos quais 57 eram então dados como entrados em Coimbra; com os veredictos de
  «Portugal no entry» já importados, o número subiu para os 63 desta nota.
