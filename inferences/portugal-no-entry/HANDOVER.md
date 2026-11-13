# Handover — «Portugal no entry»

**Data:** 2026-11-01 · **Sessão:** DeepSeek Harness (lead + subagentes) · **Objectivo deste ficheiro:** permitir recomeçar o trabalho noutra sessão, sem depender do histórico da conversa.

## TL;DR

- **Tarefa:** determinar o **lugar de entrada na Companhia** (atributo Timelink `jesuita-entrada`) dos **110 missionários portugueses da China** a quem o Dehergne deixa `E. <ano>` **sem lugar**.
- **Estado:** ver contagem no `Índice - Portugal no entry.md` (actualizada a cada lote; última: 44 alta · 38 média · 14 baixa · 14 não determinados).
- **Fonte de verdade:** esta pasta — `results/<id>.json` (uma ficha por pessoa), 110 notas `deh-<id>.md` geradas a partir delas, `tools/` (pipeline) e `Índice - Portugal no entry.md` (gerado).
- **Cópia de leitura:** vault `04 Biographies/dehergne/portugal_noentry/` — **gerada** por `tools/vault_copy.py`; não editar à mão lá.
- **Estado do plano:** os **30 casos do §7 estão todos revistos** (2026‑11‑01): 24 com lugar atribuído (directo ou por inferência) e 10 sem lugar (Abreu, Inácio Lobo, António Simões I, Marques, Teles, Leitão, Ribeiro júnior + os três bloqueados de 1727‑1734). Próximo passo: rever/consolidar (ver abaixo) — deixou de haver casos «a ler».
- **Próximo passo (novo):** — revistos 1649 (Couceiro), 1651 (Sotomaior), 1652 (Pinto II), 1678 (Costa fechado, Simões em aberto), 1685‑1694 (Pereira e Cardoso fechados; Duarte, Sousa, Marques, Teles em aberto). Seguem-se os restantes (1630, 1635, 1647, 1663, 1666, 1673, 1675, 1685, 1686, 1699, 1700, 1707, 1709, 1710) e os três bloqueados de 1727‑1734. Já fechados em 1711: **Sequeira** (Lisboa, alta) e **Francisco Alberto** (Coimbra, alta); **André Pereira** ficou em Évora (inferido, baixa).

## 1. Contexto

O Dehergne, *Répertoire des Jésuites de Chine* (1973), regista para estes missionários a entrada (`E.`) sem lugar. A tabela Obsidian «0 Portugal no entry» acrescentou, num primeiro passo manual, um lugar provisório depois de 37 nomes. O projecto: **validar essas sugestões e resolver as restantes**, com prova documental (catálogos ARSI, registo BNP, pha), uma nota por pessoa e confiança graduada.

Casas de formação mais frequentes: **Coimbra** (Real Colégio de Jesus / noviciado), **Lisboa** (Casa de S. Roque, Colégio de Santo Antão e a **Casa de Provação do Monte Olivete** — «Santo Antão» é o colégio de Lisboa, não a ilha de Cabo Verde), **Évora**, **Braga**, **Bragança**, **Porto**; e, para quem entrou já no Oriente, **Goa** ou **Macau**.

## 2. Mapa dos ficheiros e sítios

| O quê | Onde |
|---|---|
| Fichas de resultado (fonte de verdade) | `results/<id>.json` (110) |
| Notas geradas | `deh-<id>.md` (110) + `Índice - Portugal no entry.md` |
| Pipeline e método | `tools/` — `RECIPE.md`, `assemble.py`, `index_note.py`, `vault_copy.py`, `packet.py`, `hints.py`, `pha_research.py`, `read_page.py`, `fts.py`, `packets.json` |
| Cópia no vault | `~/jrc-notes/04 Biographies/dehergne/portugal_noentry/` (114 ficheiros; front matter `source_note`/`source_repo`/`copied`; comandos `pha page` convertidos em links vivos) |
| Tabela de trabalho (bandeiras 🟢/🟡/🔴) | vault `04 Biographies/dehergne/portugal_noentry/0 Portugal no entry.md` |
| Nota de tarefa do quadro | vault `01 Notes/Portugal-no-entry.md` (com `status`/`next`/`log`; aparece em [[Agents - tasks - ongoing]]) |
| Relatório de fólios em falta | vault `01 Notes/ARSI Lusitania - fólios em falta - Portugal no entry.md`; cópia canónica em `/Volumes/ARSI/ARSI Lusitania/INDICE-folios-em-falta-Portugal-no-entry.md` |
| Digitalizações ARSI (**SSD externo «ARSI»**, antes iCloud) | `/Volumes/ARSI/ARSI Lusitania/v2-2025-01-19/` — índice em `indexes/INDICE-cronologico.md` (274 catálogos, 1548‑1795, com tipo/volume/fólios); cópia antiga em `~/Library/Mobile Documents/com~apple~CloudDocs/Documents/RSD_Active_System/PROJECTS/Project-UC-China/ARSI Lusitania/v2-2025-01-19/` (não é a de referência) |
| **Índice dos catálogos ARSI** (no SSD) | `/Volumes/ARSI/ARSI Lusitania/v2-2025-01-19/indexes/` — 274 catálogos, 12 volumes: `_data/LUS-NN.json` (fonte de verdade: ano, tipo, casa, fólios, nota, evidência, correcções), `INDICE-cronologico.md`, `INDICE-sistematico-por-volume.md`, `catalogos/<nota>.md` (com as imagens), `reports/` (por volume + `CORRECTIONS.md`), `tools/check_index.py`. Consultar com `python3 tools/arsi_index.py --year 1655` (ver `tools/RECIPE.md` §2 bis‑A) |
| Instruções do pacote de índice | `/Volumes/ARSI/ARSI Lusitania/v2-2025-01-19/AGENTS.md` — ler no início da sessão; regras em §6–§8 (nunca editar as imagens `LUS. NN/`, nunca inventar fólios, corrigir pelo circuito `CORRECTIONS.md` + `_data` + nota) |

⚠️ **O directório `~/mhk-home/sources/dehergne` é hoje um stub** (só `extras/ARSI-catalogs-indexes`). O repositório vivo é **este**: `~/develop/dehergne-repertoire-mbook-air` (git, branch `main`); existe um gémeo em `~/develop/dehergne-repertoire`.

## 3. Pipeline — comandos

```bash
cd /Users/jrc/develop/dehergne-repertoire-mbook-air/inferences/portugal-no-entry

python3 tools/packet.py <id> [<id> ...]      # packet: notícia Dehergne + cronologia + linha da tabela
python3 tools/packet.py --list               # lista das 110 pessoas
python3 tools/arsi_index.py --year 1655      # ÍNDICE ARSI: que catálogo em que fólios (--note, --gaps, --volume)
python3 tools/assemble.py <id> [<id> ...]    # (re)gera deh-<id>.md a partir de results/<id>.json
python3 tools/index_note.py                  # (re)gera «Índice - Portugal no entry.md»
python3 tools/vault_copy.py --check          # simula a cópia para o vault
python3 tools/vault_copy.py                  # copia notas + índice para o vault (precisa de acesso ao vault)
```

Fluxo de fecho de um caso: **editar `results/<id>.json`** → `assemble.py <id>` → `index_note.py` → `vault_copy.py` → registar no `log` da nota de tarefa.

## 4. Esquema de `results/<id>.json`

Chaves: `id`, `name`, `lugar`, `data`, `confianca` (`alta|média|baixa|nenhuma`), `sugestao_tabela`, `validacao`, `resumo`, `biografia`, `analise` (lista de `{titulo, texto}`), `evidencias` (lista de `{citacao, comando, o_que_prova, forca}`), `nao_encontrado`, `refs_obsidian`.

Nas `evidencias`, `comando` é normalmente `open "<imagem ARSI>"` e/ou `pha page <doc> <página> --edited` — o `vault_copy.py` transforma os comandos `pha page` em links do viewer.

## 5. Método (resumo operativo)

1. **Dehergne** (pha doc 65): `E.` ano, cote (`Lus. xx, ff.`), alias, naturalidade, embarque.
2. **Wicki** *Liste der Jesuiten-Indienfahrer* (pha doc 66): data de partida — útil para fixar cronologia, não a casa.
3. **Pfister** (pha docs 47/50) e **Documenta Indica** (docs 19, 68‑92): biografia e, na DI, catálogos de casas indianas (entradas em Goa).
4. **Catálogo do ano da entrada (ou +1)** — localizar em `INDICE-cronologico.md`; ler o assento e **ler para trás até ao cabeçalho da casa** (limite prático ~50 páginas).
5. **Residência ≠ noviciado.** Um catálogo de casa a N anos da entrada prova a residência. Para valer como casa de entrada: (a) a pessoa tem poucos anos de Companhia, e (b) a casa é de noviciado.
6. **Regra do noviciado único:** de 1619 a Abril de 1630 todos os noviços da província estavam na **Casa de Provação do Monte Olivete (Lisboa)** (Franco, doc 54, p. 25). Qualquer entrada nesse intervalo ⇒ **Lisboa**.
7. **T6/T7** são suplementos dos entrados no ano — mas **confirmar o conteúdo do fólio** (ver armadilhas).
8. **Confiança:** `alta` = registo de noviciado ou declaração explícita; `média` = residência na casa de noviciado poucos anos depois; `baixa` = inferência estrutural; `nenhuma` = não estabelecido (registar os fólios negativos).

## 6. Armadilhas conhecidas (não repetir)

- **As listas de noviços podem estar em VÁRIAS casas** (2026‑11‑08). No catálogo de **1675** (Lus. 45, ff. 444‑463v) há noviços em **Coimbra** (f. 451), em **Évora** (a partir do **f. 454v**) e na **Casa de Provação de Lisboa** (noviços a partir do **f. 457**) — não só em Coimbra, como se concluíra por leitura parcial. Antes de afirmar «não havia noviços em X», verificar o *fim* de cada bloco de casa (recto e verso), e não só o meio.
- **«Não está no pha» ≠ «não existe».** Os catálogos ARSI estão em disco (SSD «ARSI», `/Volumes/ARSI`), fora do pha. Foi este erro que gerou o relatório de fólios errado (Lus. 44 II ff. 350‑440 existem).
- **SSD «ARSI»:** desde 2026‑11 as digitalizações estão no **SSD externo «ARSI»** — `/Volumes/ARSI/ARSI Lusitania/v2-2025-01-19/`. **Não há paginação iCloud, logo não é preciso aquecer as imagens.** Se o volume não estiver montado, **montá‑lo** antes de ler: a ausência do volume não é prova de que o fólio não existe. A cópia antiga em iCloud ainda existe (mesmos nomes de ficheiro), mas já não se cita por ela; os `comando` dos JSON foram migrados para o caminho do SSD.
- **iCloud (legado):** nas cópias antigas as imagens podiam estar «paginadas»; aquecer com `cat "<ficheiro>" > /dev/null`. Só relevante se se voltar a ler a cópia iCloud.
- **Lus. 41** = *Catalogus Assistentiae* de **1768** (422 imagens, +41a/+41b): dá a data de entrada e a residência 30+ anos depois — **não** a casa do noviciado.
- **pha doc 157** = registo impresso 1711‑1758, mas **só A‑E** (n.os 1‑351). O F‑J impresso não está no pha; o M‑Z não existe nos scans; a única cópia completa é o **BNP Pombalina 231** (<https://purl.pt/47525>), a que **falta o f. 106v** (maio de 1734).
- **Cabeçalhos:** «Collegium Conimbricense» ≠ «Missio Conimbricense» (Lus. 47 f. 120) — **ampliar e confirmar** o cabeçalho antes de o transcrever.
- **Numeração:** a imagem, o fólio impresso e o fólio antigo divergem (ex.: imagem `419.jpg` = f. 419v actual = f. 219v antigo = p. 420 impressa). Confirmar sempre pelo número impresso na página.
- **Notas `catalogos/*.md` do projecto**: só **duas** têm transcrição nominal (1617 e 1566); as restantes são galerias de imagens.
- **O índice do pacote vem antes de tudo.** Já existe um índice completo das digitalizações — `indexes/` no SSD, com `AGENTS.md` próprio. `indexes/_data/LUS-NN.json` dá, por catálogo, ano/tipo/casa/fólios/nota/evidência; `indexes/catalogos/<nota>.md` traz as imagens. **Não voltar a ler os índices dactilografados à mão nem varrer fólios às cegas**: usar `python3 tools/arsi_index.py --year …` e só depois abrir as imagens. Ver `tools/RECIPE.md` §2 bis‑A.
- **Divisão por casas dentro de um catálogo** não está no `_data` (que dá o intervalo do catálogo): está no índice dactilografado do volume (`LUS. NN/000i*.jpg`) e nos relatórios `indexes/reports/LUS-NN.md`. Ex.: Lus. 45 — 1649: Domus Professa f. 8, Coimbra f. 10, Évora f. 13, Colégio de Lisboa f. 18, **Domus Probationis f. 20**, Porto f. 22; trans‑tagano de 1651: Évora f. 57, Vila Viçosa f. 62v, Faro f. 63, Portalegre f. 63v, Elvas f. 65v.
- **As listas de noviços podem ocupar DUAS páginas.** No catálogo de 1654 a lista «Novitij» do Colégio de Coimbra vai do f. 79 (nn. 161‑176) ao **f. 79v** (nn. 177‑191) — a sessão anterior leu só o recto e concluiu (mal) que Manuel Pinto II não estava nela. Ler sempre recto **e** verso até ao cabeçalho da casa seguinte.
- **O catálogo de 1696 (Lus. 46, imagens 314‑343v = fólios carimbados 319‑349) regista datas de entrada**: cada assento traz «**Ing.** <dia> <mês> <ano>» (ex.: «Ing. 4 Sept. 626»), ao contrário dos catálogos habituais. É a fonte provável das datas exactas que Dehergne dá para entrantes do século XVII — a explorar caso a caso (atenção ao desvio imagem↔fólio deste volume: +5/+6 no fim).
- **Lacunas declaradas no próprio índice** (checar antes de dizer «não existe»): LUS. 47 ff. 253‑349 não digitalizados; sem Catalogus II no LUS. 46 para 1693; sem Catalogus III no LUS. 47 para 1717; LUS. 43 sem índice dactilografado (segmentos inferidos ⚠️); LUS. 46a é variante do catálogo de 1700.
- **T6 enganadores:** o «T6» de 1678 (Lus. 46 f. 22) é o *Supplementa* com os «Excierunt» (saídas), não entrantes; o «T6» de 1700 (Lus. 47 f. 1) é o *Catalogus Missionariorum* 1696‑1700 (partidas para a Índia).
- **Regra do noviciado único em Lisboa, de Junho de 1685 ao fim de 1690** (António Franco, *Imagem da virtude… Évora*, doc 52, **p. 49-50**): em 1685 o Geral mandou reduzir «a hum só Noviciado de Lisboa os tres da Provincia» (Coimbra, Lisboa, Évora), com execução em Junho de 1685; «Persistio esta mudança … até o anno de 1690», e a **restituição dos noviciados a Coimbra e Évora começou a executar-se em Janeiro de 1691** («nella se persevera até o dia de hoje»). Logo: **entradas de Junho de 1685 a Dezembro de 1690 ⇒ Lisboa** (prova institucional, média se faltar a lista nominal); **a partir de 1691 voltou a haver três noviciados** e o lugar tem de vir das listas nominais (em 1711 há listas em Coimbra ff. 127v‑128, Évora f. 135 e Lisboa ff. 142v‑143v). Os catálogos de 1685/1686 confirmam a fase única (noviços só na Domus Probationis; Lus. 39, T4 de 1686, ff. 140‑143v).
- **O «T1 1651» (Lus. 45 ff. 57‑64v) é o caderno trans‑tagano** («Pro Domo & Collegiis Transtaganis»), não a província inteira.
- **Erros já corrigidos (não reverter):** doc 28 p. 20 (Luís da Gama → «Luiz da Gama … Évora»); Zuzarte (Abrantes/Guarda em 1636, «de Lx.ª» em 1639, Loures em Dehergne); «Missio» → «Collegium» em Lus. 47 f. 120; Lus. 41 disponível; ff. 350‑440 do Lus. 44 II existem.

## 7. Os casos em aberto (ordem de ataque)

Os fólios da coluna «Próximo catálogo a ler» vêm do índice do pacote (`indexes/_data`, ver §2 bis‑A e `tools/arsi_index.py`), não de estimativas. Atalho: `python3 tools/arsi_index.py --year 1678`.

| Entrada | Pessoa | Próximo catálogo a ler | Estado |
|---|---|---|---|
| 1624 | Inácio Lobo | 1625 T1 | verificado: **ausente** (só Luís Lobo); Dehergne diz que saiu da Companhia — provável impossibilidade |
| 1630 | Manoel Soares | 1633 T1 (Lus. 44 II ff. 481‑511) | **fechado (2026‑11‑01)**: «Fr. Manoel Soares de Póvoa, bispado de Portalegre, 19 anos, 3 de Companhia, humanista» (f. 500 n.º 426), no bloco de **Évora** (não Coimbra: Coimbra = n.º 162‑341 = os 180 do T3) ⇒ **Évora, média** (Évora tinha noviciado: «Irmãos noviços» n.º 460‑477; falta a lista de 1630‑32) |
| 1635 | Luís de Moura | 1636 T1 (Lus. 44 II ff. 529‑554) | **fechado (2026‑11‑01)**: «Fr. Luis de Moura, N. de Lx.ª, 20 anos, 10 meses de Companhia, coadjutor espiritual» (f. 535v n.º 135), na lista «Irmãos Nouiços» da «Casa da Prouaçaõ» ⇒ **Lisboa (Casa de Provação), alta** |
| 1647 | Manuel Carvalho I | 1649 T1 (Lus. 45 ff. 8‑28v) | **fechado (2026‑11‑01; leitura corrigida em 2026‑11‑07)**: «Fr. Emmanuel de Carvalho, Ulyssip., an. 16; Societ. Mens. 11» (f. 21 n.º 438 — o copista escreve o 11 numa forma que parece «ij»; a sequência da lista, 13‑12‑11, confirma-o), na lista «Novitij» da **Domus Probationis Ulyssiponensis** ⇒ **Lisboa (Casa de Provação), alta** |
| 1648 | João de Abreu | 1651 trans‑tagano (Lus. 45 f. 61v n.º 99) | **lido e corrigido (2026‑11‑07)**: «Fr. Ioannes d'Abreu Elvensis, annorum 17, vires mediocres, habet societatis annos duos cum dimidio, Rhetoricus» — o catálogo de 1651 é uma lista contínua por graus de estudo (sem casas), e a linha «Philosophus primi anni» pertence ao n.º 89 (não é secção). Confirmados Elvas, 17 anos e 2,5 de Companhia (entrada 1648/49); **sem casa** ⇒ lugar **em aberto** |
| 1649 | João Couceiro | cote *Lus. 45, 180* (caderno de 1655) | **fechado (2026‑11‑01)**: f. 180 n.º 111 do «Catalogus primus Collegii Conimbricensis 1655» — 22 anos, 6 de Companhia, 2.º ano de filosofia ⇒ entrada 1649 confirmada; **Coimbra (inferido), média**; Lisboa não excluída |
| 1651 | Diogo de Sotomaior | 1654/55 T1 trans‑tagano (Lus. 45 f. 116v) e T5 (índice, f. 100v); 1661 T2 (f. 290) | **fechado como alta (2026‑11‑08)**: noviço da **Casa de Provação de Lisboa** no catálogo trans‑tagano de 1654/55, f. 116v, n.º 22: «Fr. Jacobus de Sottomayor, ex oppido Vianna, an. 19, **Admisus 15 Martij an. 1654**»; o **índice** do mesmo catálogo (T5, «Irmãos Estudantes», f. 100v) regista «Fr. **Diogo** de Sottomayor» (o «Jacobus» é lapso ou segundo nome — não há outro Sottomayor no índice). Em 1661 estava no Colégio de Évora com os votos simples (f. 290, n.º 143). A data do Dehergne (**E. 1651**) está errada: entrou em **Março de 1654** ⇒ **Lisboa (Casa de Provação), alta** |
| 1652 | Manuel Pinto II | 1654 T1 (Lus. 45 ff. 75‑84v) e 1696 T1 (Lus. 46 ff. 314‑343v) | **reaberto e fechado como não determinado (2026‑11‑08)**: a cota da notícia do Dehergne («Lus. 46, 322») é do catálogo de **1696**, não de 1652 — o n.º 56 (f. 322 carimbado, imagem 317) é um «P. Manoel Pinto Conimbricensis», docente do Colégio de Coimbra, com «Ing. 14 Mart. 652»; um homem vivo num catálogo de 1696 não pode ter morrido em 1692 (HS 49, 66v, não possuída), e a naturalidade difere (Porto vs. Coimbra). A entrada de 1654 que eu tomara por ele (f. 79v, n.º 182) é «Fr. Manoel **Glz**» (Gonçalves). ⇒ **não determinado; informação inconsistente no Dehergne** |
| 1663 | João Fernandes Fou | 1672 T1 (Lus. 45 f. 394), 1673 T10 (f. 443) e 1675 T1 (f. 445v) | **fechado como não determinado (2026‑11‑08)**: a notícia do Dehergne confunde **duas pessoas**. O f. 394 (1672), que ele cita para a entrada, é «Fr. **Ignatius Pereira**, ex insula vulgo Madeira, an. 32, Societ. 9» — é dele a naturalidade madeirense, o nascimento em 1640 e a entrada em 1663; o mesmo Inácio está **vivo** em 1675 (f. 445v: 34 anos, 13 de Companhia). O verdadeiro João Fernandes Fou é o defunto da lista de 1673 (f. 443): «Fr. Joannes Fernandes obijt in navigatione ad Indiam die 18. April. 1673» — sem dados de nascimento nem de entrada ⇒ **não determinado; informação inconsistente no Dehergne** |
| 1666 | Francisco Simões | 1665 T1 (Lus. 45 ff. 309‑332v) — último catálogo antes do hiato | **revisto (2026‑11‑08)**: entrou a 28 Out. 1666 e embarcou **noviço** a 22 Abr. 1668 (W 1107: «Ir. Francisco Simóes, Novize»); **não há catálogo da província para 1666‑1668** (Lus. 45 acaba em 1665, Lus. 46 começa em 1675) e o Dehergne não cita cota da Lusitânia (só JS, SF, Goa 27, Lus. 10). Em 1665 todos os noviços da província estavam na **Domus Probationis de Lisboa** (ff. 322‑323) e Évora estava suprimida ⇒ **Lisboa (Casa de Provação), média** (inferência institucional, sem assento nominal). Índia 1668‑1690 sem fontes no arquivo; votos em Goa a 2 Fev. 1685 (Lus. 10, 254) |
| 1673 | José Soares | 1675 T1 (Lus. 45 ff. 444‑463v) e catálogos de 1678‑1685 (Lus. 46) | **reaberto e fechado como não determinado (2026‑11‑08)**: a identificação com «Frat. Josephus Teixeyra, ex oppido S. Combadão» (noviço de Coimbra em 1675, f. 451 n.º 213) caiu — esse noviço tinha **13 meses** de Companhia em 1675 (entrada em 1674), e José Soares entrou em **Março de 1673**; em 1678 os Teixeiras de Coimbra têm **10‑11 anos** (outros homens) e continuam em 1681 e 1685, depois do embarque de 1680. O próprio Dehergne escreve «E. (nous ne le trouvons pas aux catal. de Lus, ni de Goa)». ⇒ **não determinado; sem assento de noviço** |
| 1675 | Simão Pinto | 1678 T1 (Lus. 46 ff. 1‑21v) e 1675 T1 (Lus. 45 ff. 444‑463v) | **fechado como não determinado (2026‑11‑08)**: em 1678 é «Fr. Simon Pinto, S. Pedro do Sul, an. 24, fuit 3, studet litteris Humanioribus» (Lus. 46, f. 16, n.º 523), no **Colégio de Braga** — residência, não noviciado. O catálogo de 1675 é anterior à sua entrada e tem noviços em **Coimbra** (f. 451) e em **Évora** (a partir do f. 454v — correcção de 2026‑11‑08): duas casas possíveis, sem catálogos de 1676‑77 ⇒ **não determinado** (retirada a atribuição anterior a Coimbra) |
| 1678 | André da Costa | 1678 T1 (Lus. 46 ff. 1‑21v; o f. 22 é o T6) | **fechado (2026‑11‑01)**: noviço da **Domus Probationis de Lisboa** no catálogo de 1681 — «Fr. Andreas da Costa. Bracharensis, an. 18 et 3 menses. Societ. 21 menses» (f. 70v, n.º 446) ⇒ **Lisboa (Casa de Provação), alta** |
| 1678 | António Simões I | 1678 T1 (Lus. 46 ff. 1‑21v; o f. 22 é o T6) | **revisto (2026‑11‑01)**: ausente das quatro listas de noviços (Lisboa e Coimbra, 1678 e 1681) ⇒ entrou depois do catálogo de 1678; noviciado em 1678‑80, sem catálogo; **em aberto** (Lisboa ou Coimbra) |
| 1685 | António Freire | 1685 T1 (Lus. 46 ff. 118‑151v); ver 1685 T4 (Lus. 39 ff. 136‑139v) | **fechado (2026‑11‑01)**: «Fr. Antonius Freyre» na lista «Novitii Scholastici» da **Domus Probationis** no T4 de Dez. 1685 (Lus. 39, f. 140 carimbo = imagem `LUS. 39/138.jpg`) ⇒ **Lisboa, alta**; a cote de Dehergne (Lus. 46, 198v) é residência de 1690 |
| 1686 | Francisco Barbosa | 1686 breve (Lus. 39 f. 144), 1693 T1 (Lus. 46 f. 255v), W 1329 e 1696 (Lus. 46 ff. 314‑343v) | **fechado como alta (2026‑11‑08)**: noviço nomeado na «Domus Probationis Ulyssiponensis» do catálogo breve de Nov. 1686 (Lus. 39, f. 144 carimbado = imagem 142): «Fr. **Felix Barbosa**»; o catálogo de 1693 (Lus. 46, f. 255v carimbado, n.º 132) dá «ingressus 21 Jan. 1686»; **W 1329** chama-lhe «P. Francisco Barbosa» (117.ª expedição, 1694); e no catálogo de **1696** desaparece do bloco de Coimbra (continuam José de Freitas e Domingos de Cabo, seus vizinhos de 1693) ⇒ embarque em 1694 confirmado. Cota do Dehergne «225v» = gralha por 255v; o «Felix» do índice de 1696 é «Felix **Barreto**». ⇒ **Lisboa (Casa de Provação), alta**; reserva única: prenome Félix vs Francisco |
| 1690 | Félix‑José Pereira | 1690 T1 (Lus. 46 ff. 192‑218v) | **fechado (2026‑11‑01)**: noviço da **Domus Probationis de Lisboa** no catálogo de 1690 — «Fr. Josephus Pereira … initi Societ. 14 Januarii an. 1690» (f. 208, n.º 412; data exacta do Dehergne) ⇒ **Lisboa (Casa de Provação), alta** |
| 1690 | João Duarte | 1690 T1 (Lus. 46 ff. 192‑218v) | **fechado por inferência (2026‑11‑01); corrigido em 2026‑11‑08**: entrou a 17 Jul. 1690, dentro do período de noviciado único em Lisboa (Jun. 1685‑Dez. 1690) ⇒ **Lisboa (Casa de Provação), média** (regra institucional; sem lista nominal de 1690). O assento do catálogo de **1700** (Lus. 46 a, f. 19, n.º 339) que eu usara para «confirmar» a data é de um **homónimo**: «Fr. Ioannes Duarte, ex opp. Monte major… natus 29 Nov. 1671… Rhetoricus» — o nosso embarcou em 1696 (W 1361) e estava na China em 22 Abr. 1700 |
| 1692 | João Francisco Cardoso | 1693 T1 (Lus. 46 f. 272v) e 1696 T1 (Lus. 46 f. 326) | **fechado como alta (2026‑11‑08)**: noviço da **Domus Probationis de Lisboa** no catálogo de 1693 (f. 272v, n.º 420): «Fr. Franciscus Cardozo, ex oppido Porto de Mós, Leiriensis, ingressus Societ. 22 Decembris an. 692» — nome, naturalidade e data coincidem com o Dehergne, e o prenome é o que ele próprio usava («Franciscus (sans João) Cardozo»). A cota «Lus. 46, 326» é o catálogo de **1696**, onde está no bloco de Coimbra (n.º 162, mesma data) — residência posterior ⇒ **Lisboa, alta**. Idade divergente (cat. 1673 vs Dehergne 1677) registada |
| 1693 | Manuel Marques | 1693 T1 (Lus. 46 ff. 242‑295v) | **revisto (2026‑11‑01/02)**: entrou a 25 Nov. 1693 — já depois da restituição dos noviciados (Jan. 1691), fora da regra do noviciado único; sem lista nominal do biénio ⇒ **em aberto** |
| 1693 | Manuel Teles | 1693 T1 (Lus. 46 ff. 242‑295v) | **revisto (2026‑11‑01/02)**: entrou a 24 Ago. 1693, fora da regra do noviciado único (restituição em Jan. 1691); sem lista nominal ⇒ **em aberto** (Dehergne anota a variante «E. 25 set. 1697, Évora») |
| 1694 | Manuel de Sousa | 1696 T1 (Lus. 46 ff. 314‑343v) | **fechado por inferência (2026‑11‑01)**: entrou a 6 Set. 1690 ⇒ **Lisboa (Casa de Provação), média** (noviciado único desde Jun. 1685); sem confirmação nominal (lacuna de 1691‑92) |
| 1699 | Teotónio Leitão | 1700 T1 (Lus. 47 ff. 8‑33v; variante Lus. 46 a ff. 1‑39v) | **revisto (2026‑11‑01/02)**: não figura nas listas de noviços de 1700; a regra de 1685 já não se aplica (restituição em 1691) e falta a lista dos noviços coadjutores ⇒ **em aberto** |
| 1700 | Manuel Ribeiro júnior | 1700 T1 (Lus. 47 ff. 8‑33v; variante Lus. 46 a ff. 1‑39v) | **revisto (2026‑11‑01/02)**: não está nas listas de noviços de 1700 (nn. 393‑436); a regra de 1685 já não se aplica ⇒ **em aberto** |
| 1707 | André Pereira | 1711 T1 (Lus. 47 f. 133v) | **fechado por decisão do investigador (2026‑11‑08)**: «Não há informação suficiente. Biografia irrelevante.» — a inferência anterior (Évora, pela residência no colégio em 1711) foi retirada; sem lista de noviços de 1707‑09 ⇒ **não determinado** |
| 1709 | Luís de Sequeira | 1711 T1 (Lus. 47 ff. 118‑151) | **fechado (2026‑11‑01)**: noviço da **Domus Probationis de Lisboa** no catálogo de 1711 — «Fr. Ludovicus de Sequeira … natus 17 Jan. 1694. ingressus Societ. 1 Sept. 1709» (f. 143, n.º 585) ⇒ **Lisboa (Casa de Provação), alta** |
| 1710 | Francisco Alberto | 1711 T1 (Lus. 47 ff. 118‑151) | **fechado (2026‑11‑01)**: noviço no **noviciado anexo ao Colégio de Coimbra** no catálogo de 1711 — «Fr. Franciscus Albertus Brigantinus Dioec. Mirandensis … ingressus Societ. 3 Mart. 1710» (f. 128, n.º 228, lista «Novitij Scholastici pertinentes ad Provinciam») ⇒ **Coimbra, alta** |
| 1727 | João de Seixas | BNP 231 / Lus. 48 | bloqueado (Lus. 48 ausente; J do BNP lido sem ele) |
| 1729 | Manuel José | BNP 231 / Lus. 48 | bloqueado (M do BNP lido sem ele) |
| 1734 | João Simões | BNP 231 (falta f. 106v) / Lus. 48 | bloqueado |

## 8. Como recomeçar (passo a passo)

> [!important] **Ramo e PRs.** O trabalho desta revisão vive no ramo **`portugal-no-entry-review`**; o `main` local acompanha o `origin/main` (que só muda por PR). **Não abrir PR sem instrução explícita do investigador** — o PR só se cria quando a revisão dos lugares de entrada estiver concluída.

1. `cd /Users/jrc/develop/dehergne-repertoire-mbook-air && git status` (deve estar no ramo `portugal-no-entry-review`; o `main` fica intacto).
2. Ler `tools/RECIPE.md` (método detalhado e variantes de nomes) e o `AGENTS.md` do pacote de índice do SSD
   (`/Volumes/ARSI/ARSI Lusitania/v2-2025-01-19/AGENTS.md`); localizar o catálogo com `tools/arsi_index.py`.
3. Escolher o próximo caso da tabela §7 e abrir `results/<id>.json` + `tools/packet.py <id>`.
4. Localizar o catálogo em `INDICE-cronologico.md`, aquecer as imagens e ler (assento → cabeçalho da casa).
5. Actualizar o JSON (lugar, data, confiança, evidência com fólio/página, análise, não encontrado) e correr o pipeline (§3).
6. Actualizar o `log` da nota de tarefa (`01 Notes/Portugal-no-entry.md`) e, se o estado mudar, este handover.
7. Manutenção: se o repositório mudar de sítio, actualizar o `path` na nota de tarefa e o `source_repo` no front matter das cópias do vault (`tools/vault_copy.py`).

## 9. Histórico resumido

- **2026-10-16** — relatório de fólios em falta; primeira cópia das notas para o vault.
- **2026-10-19** — criação das 110 notas, `results/`, índice e ferramentas.
- **2026-10-22** — Lus. 41 esclarecido; pha doc 157 (A‑E); correcção da transcrição de doc 28 p. 20.
- **2026-10-23** — índice cronológico dos 270 catálogos; lista dos casos com «look‑back»; verificações Caetano Lopes, Zuzarte (1636/1639), Lucas Correa (1633, f. 490v).
- **2026-10-24/25** — Inácio da Costa = Inácio Nunes (1625 f. 419v n.º 288) ⇒ Lisboa (Monte Olivete); Lucas Correa revisto para Lisboa; estado fixado em 37/33/10/30.
- **2026-11-01** — nota de tarefa preenchida e movida para `01 Notes`; este handover criado.
- **2026-11-01 (2.ª sessão)** — pasta `inferences/portugal-no-entry/` retirada do `.gitignore` e versionada (commit inicial, 312 ficheiros); **digitalizações ARSI migradas para o SSD externo «ARSI»** (`/Volumes/ARSI/ARSI Lusitania/v2-2025-01-19/`) — caminhos dos JSON e documentação actualizados. Casos do §7 revistos: **Couceiro** (Coimbra inferido, média; cote f. 180 n.º 111 localizado) e **Abreu** (Évora 1651 = residência; ausente dos noviciados de 1649 ⇒ entrada provavelmente 1649, lugar em aberto); depois **Sotomaior** (Lisboa/Casa de Provação, baixa) e **Pinto II** (noviço em Coimbra em 1654, f. 79v n.º 182 ⇒ Coimbra, média); **André da Costa** (noviço da Domus Probationis de Lisboa em 1681, f. 70v n.º 446 ⇒ Lisboa, alta), **Félix‑José Pereira** (idem em 1690, f. 208 n.º 412 — número e fólio corrigidos em 2026‑11‑07 ⇒ Lisboa, alta) e **João Francisco Cardoso** (idem em 1693, f. 272v n.º 420 ⇒ Lisboa, média); revistos sem resultado Duarte, Sousa, Marques, Teles e António Simões I (lacunas de catálogo). Estado: 44 alta · 38 média · 14 baixa · 14 não determinados. Registado o **pacote de índice das digitalizações** (`indexes/` + `AGENTS.md` no SSD, 274 catálogos) e criado o atalho `tools/arsi_index.py`.

## 10. Ligações úteis

- Viewer pha: `http://127.0.0.1:8765/doc/<slug>/p<NNN>`; exemplos: Dehergne `reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-de-1542-a-1800`, Wicki `reference-works-wicki-liste-jesuiten-indienfahrer-1967`, Pfister `pfister-notices-notices-biographiques-et-bibliographiques-sur-pfister-louis-t1` (e `-t2`), François `franco-imagens-franco-imagem-virtude-coimbra-1719-v1`, catálogo 1625 `jesuit-catalogues-jesuit-cat-type1-portugal-1625-t1-lus-44ii-410`.
- BNP Pombalina 231: <https://purl.pt/47525>.
- Índice dos catálogos (pacote completo): `/Volumes/ARSI/ARSI Lusitania/v2-2025-01-19/indexes/` —
  `INDICE-cronologico.md`, `INDICE-sistematico-por-volume.md`, `catalogos/`, `reports/`, `_data/`;
  instruções em `.../AGENTS.md`; atalho de consulta `tools/arsi_index.py`.
- Nota de tarefa: `01 Notes/Portugal-no-entry.md` (quadro de tarefas).
- Relatório de fólios: `01 Notes/ARSI Lusitania - fólios em falta - Portugal no entry.md`.
- Nota de método: `Determining college or noviciate from catalog reference 2026-10-19.md`.
- Inventário dos catálogos da Documenta Indica: `01 Notes/Documenta Indica - catálogos.md`.

## 11. Lote novo (2026-11-13, madrugada) — lista «sem lugar na BD»

O trabalho passou a usar como lista de trabalho a nota do vault
`Portugal no entry - sem lugar na BD` (regenerada por `tools/sem_lugar.py`), que cobre
**todos** os jesuítas portugueses com `jesuita-entrada` = `?` ou ausente (83 casos sem ✓;
a antiga `0 Portugal no entry` só tinha os 110 missionários da China com embarque).

### Piloto: os 18 casos com LUS + embarque (entradas 1721-1749)

Fonte primária: **registo dos entrantes da província, BNP Pombalina 231** (1711-1758),
na edição impressa com coluna NOVICIADO — pha **doc 157** (1910, n.os 1-351, A-E) e
**doc 208** (1911, n.os 352-940, F-J). Lido nas variantes `--edited` (`jesuit-cat-1900`).

- **Resolvidos (alta)**:
  - `deh-fernando-pereira` → **Coimbra** (Noviciado), 1721-04-22 — doc 208 p. 3, n.º 376
    («Fernando Pereira | Rio Tinto (Porto) | … | Coimbra | 22 abril»).
  - `deh-jose-rosado` → **Évora** (Noviciado), 1729-10-26 — doc 208 p. 27, n.º 693
    («José Rozado | Vimieiro (Evora) | … | Evora | 26 out.»).
- **Ausentes do registo A-J (10)**: agostinho-da-silva, antonio-saverio-falcao,
  antonio-simoes-iii, francisco-da-silva-iii, francisco-pinto-ii, gregorio-seco,
  jose-da-silva, jose-de-araujo, jose-galvao, joao-da-fonseca-ii. Todos com entrada
  posterior a 27-Abr-1735 e destinados às missões: é compatível com o **Noviciado das
  Missões da Índia (Arroios, Lisboa)**, cujos noviços o registo BNP exclui. **Sem prova
  direta**: as cotas de Dehergne são Lus. 48/49, volumes **não digitados** no SSD.
  Registados como «não determinado» com a hipótese e os fólios negativos.
- **Letras M-L-T (5)**: luis-duarte, manuel-da-motta, manuel-de-silva,
  manuel-gomes-formao, tome-da-silva. O impresso só publica A-J; é preciso o
  **manuscrito BNP 231** (secções L/M/T; imagens apagadas — re-descarregar de
  https://purl.pt/47525, mapeamento imagem≈2×fólio+7/8; falta o f. 106v).
- **Dados inconsistentes (1)**: `deh-inacio-francisco` — nascimento (1725-08-14)
  posterior à entrada (1724-08-24); ausente do registo A-J. Rever a transcrição.

### Ferramentas novas

- `tools/packets_build.py` — gera/actualiza `packets.json` a partir da BD (o pipeline
  de `assemble.py`/`index_note.py` já serve os ids novos); `packets.json` passou de 110
  para 128 entradas.
- `tools/sem_lugar.py` — regenere a lista «sem lugar na BD»; incorpora `results/<id>.json`
  na coluna `nome` (link à nota de análise + lugar + bandeira).

### Estado e próximo passo

- `results/<id>.json` e `deh-<id>.md` escritos no repo para os 18; `Índice - Portugal no
  entry.md` regenerado (128 pessoas: 49 alta · 39 média · 9 baixa · 31 não determinado).
- **Pendente de aprovação** (escrita no vault): `tools/vault_copy.py` (copiar as 18 notas
  novas) e `tools/sem_lugar.py` (regenerar a tabela de trabalho). O `--check` de ambos
  foi verificado.
- Seguir por: (1) descarregar do BNP 231 os fólios das secções M/L/T e ler os 5 assentos;
  (2) procurar Lus. 48/49 (ou outra cópia) para confirmar Arroios nos 10 casos; (3) abrir
  o manuscrito BNP para os A-J ausentes, para excluir lacunas de transcrição.

### Actualização 2026-11-13 (madrugada, 2.ª parte) — BNP 231 e Arroios

**Resolvido:** `deh-manuel-da-motta` → **Coimbra**, 19-V-1736, confiança alta. Manuscrito
BNP 231, **f. 136r** (imagem `hires_000279.jpg`): «Manoel de Motta alim M.el de Sylva
Motta n.º de Braga … entrou em Coimbra p.º Estud.ª desta Prov.ª aos 19 de Maio de 1736».

**Secções do manuscrito lidas** (imagens em `results/_scratch/bnp47525/`):
- **L** (imagens 243–251, ff. 149–150): lida integralmente; **não há entrada em 1746**
  (salta de 16-I-1745 para 31-VII-1747). O único «Luiz Duarte» é outro (b. 1740,
  Lisboa, entrou em Évora 1757). `deh-luis-duarte` fica «não determinado».
- **M** (imagens 265–291, ff. 129–141): `deh-manuel-da-motta` resolvido acima;
  `deh-manuel-de-silva` (1747) **não encontrado** — há uma entrada fortemente
  cancelada em f. 138v-139r (imagem 284), ilegível; notar que o .cli tem 17470406
  mas o `obs` da mesma linha diz «E. 6 août 1747 (Lus. 48, 364)»; `deh-manuel-gomes-formao`
  (13-II-1734) **não encontrado** no bloco de 1734 (f. 135v).
- **T**: o bloco não está nas imagens 435–465 (esse trecho é sobretudo folhas em branco,
  pp. 205–232; a secção V começa em p. 233 e X termina em p. 239). Descarregadas as
  imagens 395–434 (pp. ~165–204) para localizar o bloco Tomé/Tomás.
- **V** (imagens 463–464, pp. 233–234) e **X** (imagem 483, p. 239) lidos para
  calibração; o registo termina em X.

**Arroios — o que o pha diz (e não diz):**
- **Não há listas nominais de noviços de Arroios no arquivo.**
- Notas-memória do pha: `noviciados-da-provincia-portuguesa.md` (dois noviciados
  separados em Lisboa — Monte Olivete, o da Província, e **Arroios, para as missões,
  fundado em 1705**; em **1749: 23 noviços em Arroios**; fontes doc 64 pp. 32-36 e
  doc 129 pp. 86, 92-93); `novicos-de-coimbra.md` (lista de Coimbra, só até ~1719).
- Descrições: **doc 16** (Franco, *Synopsis Annalium*, p. 16) — «Domus tironum
  Ulysipone pro missionibus Indicis ad fontem Arroyum», fundação 1705, casa quase
  concluída em 1721; **doc 64** p. 32 — os dois noviciados de Lisboa.
- O **próprio registo BNP 231 regista «Arroios» como noviciado** em pelo menos dois
  assentos da edição impressa: **doc 208 p. 10, n.º 458** (Francisco da Cunha) e
  **doc 208 p. 32, n.º 750** (José Lourenço). Logo o registo não exclui
  sistematicamente os noviços de Arroios; a ausência dos nossos nomes é significativa,
  mas **não conclusiva**.
- **Wicki (doc 66)**: não menciona «Arroios» (procura no texto completo sem resultados),
  mas as suas entradas remetem para **«Zus. 48, …»** — as *Zusätze* do ARSI **Lus. 48**,
  exactamente os volumes citados por Dehergne e **não digitalizados** no SSD.
  É aí que se confirmaria Arroios (ou outra casa).

**Consequência:** os 10 casos A-J sem assento no registo ficam «não determinado» com a
hipótese **Arroios (Lisboa)** documentada (fundação 1705, 23 noviços em 1749, registo
que inclui Arroios duas vezes, Zusätze do Lus. 48 em Wicki). Próximo passo obrigatório:
obter o ARSI **Lus. 48/49** (Zusätze), ou uma cópia, para fechar estes casos.

### Actualização 2026-11-13 (madrugada, 3.ª parte) — fecho do piloto

- **Tomé da Silva**: bloco **T** do BNP 231 lido integralmente (f. 214-215; imagens 433-435).
  Os assentos Tomé/Tomás/Thomé vão de 1711 a **1755** e **não há nenhum de 1746** (o último é
  Thomaz da Fonseca, nascido em 1739, entrado em 1755). Confirmada a ausência → «não determinado»,
  com a hipótese Arroios (como os restantes).
- **Manuel de Silva**: ausente do bloco de 1747 da secção M; há uma entrada fortemente cancelada
  em f. 138v-139r. O `.cli` tem 17470406 mas o `obs` diz «E. 6 août 1747 (Lus. 48, 364)» —
  incoerência a rever na transcrição.
- **Secção L**: lida (imagens 243-251); não há entrada em 1746 — salta de 16-I-1745 para
  31-VII-1747. Único «Luiz Duarte» do volume é outro (b. 1740, Lisboa, entrou em Évora em 1757).
- **Contagem final do Índice** (128 pessoas): **50 alta · 39 média · 9 baixa · 30 não determinado**
  (o `deh-manuel-da-motta` passou a alta: Coimbra, 19-V-1736).
- **Estado do piloto**: 18 casos — 3 resolvidos com alta (Fernando Pereira Coimbra 1721;
  José Rosado Évora 1729; Manuel da Motta Coimbra 1736), 15 «não determinado» com evidência
  negativa documentada e a hipótese Arroios para os missionários de 1705+.
- **Tarefa seguinte**: obter o ARSI **Lus. 48/49** (Zusätze, citadas por Dehergne e Wicki) para
  confirmar Arroios; rever a transcrição de `deh-manuel-de-silva` (data de entrada) e
  `deh-inacio-francisco` (nascimento posterior à entrada).

### Lote seguinte (2026-11-13, manhã) — 8 casos do grupo «?» + LUS

Seleccionados da lista de trabalho os casos com entrada 1711-1758 e inicial A-J (os que o
registo impresso BNP 231 pode cobrir) e o único «sem atributo» com E. nesse intervalo.

- **Resolvido**: `deh-jose-de-sousa` → **Coimbra**, 12-II-1712, confiança alta.
  BNP 231, n.º 532 (pha doc 208, p. 16): «José de Souza | Murga (Braga) | … | Coimbra |
  12 fev. | Schol.» no ano de 1712 (herdado do n.º 531). Dehergne dava «E. 26 févr. 1712
  (Lus. 47, 192)» sem lugar — o registo dá o noviciado e corrige o dia.
- **Não determinado com documentação** (ausentes do registo A-J; cotas Lus. 49/JS 134 não
  digitalizadas; hipótese Arroios): agostinho-de-avellar (E. 7-XII-1745, JS 134); 
  antonio-simoes-ii (E. 15-I-1746, Lus. 49,58); domingos-da-silva (E. 31-X-1734, JS 134);
  francisco-pina (E. 30-IX-1745, Lus. 49,59); joaquim-de-azevedo (E. 15-VI-1746, Lus. 49,56v).
- **Casos com problema de identificação** (não resolvidos de propósito):
  `deh-jose-de-almeida-iii` — candidato no registo (n.º 830, doc 208 p. 38: Arcos, Coimbra,
  b. 3-I-1729, noviciado Coimbra, maio 1745, «para a Prov. de Goa»), mas conflitua com
  Dehergne («E. vers 1750 pour la mission de Chine», Lus. 49, 87/103) e com Wicki (noviço
  de 2.º ano para a China em 1753); `deh-jose-de-lima` — dois homónimos (E. 1741 Lisboa vs
  E. 1754 Aguiar), nenhum localizável no registo.
- **Índice**: 136 pessoas (51 alta · 39 média · 9 baixa · 37 não determinado).
- **Ferramenta**: `packets_build.py` passou a 136 entradas.

### Lote LUS ≤ 47 (2026-11-13, manhã) — casos anteriores a 1711 resolvidos nos catálogos do SSD

Filtro: casos da lista sem nota e sem `-ref`, com cota `Lus. ≤ 47` cujo volume está no SSD
(LUS 39, 40, 40a/b, 41, 41a/b, 42, 43 II a/b, 44 I/II, 45, 46, 46a, 47). Método: ler o
catálogo **do ano de entrada ou do ano seguinte** (T1/T2/T3 por casas, com as listas de
noviços no fim de cada colégio), ou os **suplementos** (T6/T7) imediatamente posteriores.

**Resolvidos (6):**
- `deh-francisco-da-silva-i` → **Coimbra**, 1681, alta. Lus. 46, f. 61 (img. 061.jpg), n.º 226,
  «Fratres Novitii Scholares» do Colégio de Coimbra: «Fr. Franciscus da Sylva. Lamecensis…
  an. 17. Societ. incipit 1.um Probationis an.».
- `deh-simao-rodrigues-de-azevedo` → **Paris**, 15-VIII-1534, alta. Co-fundador; Dehergne n.º 718
  diz «E. 15 août 1534, Paris et 27 sept. 1540, Rome» (a Companhia só foi aprovada em 1540).
- `deh-diego-goncales` → **Évora**, 22-IV-1590, alta. Lus. 44 I, f. 34 (img. 053v.jpg), «Supplementa
  I & II Catalogi» Jan. 1591, «Collegio de Euora / Nouiços estudantis», n.º 1: «Diego gz de la
  ciudad de Tauira [Tavira]… Entró de la Compª a 22 de Abril de 90». (Idade lida 19 ≠ nasc. 1568 —
  divergência registada.)
- `deh-domingos-pereira` → **Évora**, 12-XI-1602, média (provável). Lus. 44 I, f. 190v (img. 190.jpg),
  n.º 476: «H. Domingos ferrera nat de Aluito… entro en Euora por estudiante a 12 de Noviembre de 1602».
  Tudo coincide (Alvito, idade, data) menos o apelido, escrito «ferrera»; Dehergne n.º 616 cita
  Lus. 44 I, 200 (catálogo de 1604, onde figura como coadjutor em S. Antão).
- `deh-francisco-roiz` → **Coimbra**, 1594, média (provável). Lus. 44 I, f. ~142 (img. 141.jpg), n.º 366,
  «Hermanos Estudiantes» do Colégio de Coimbra: «H. Frco Roiz de Fan, Arcebapado de Braga… da Compª 3,
  oye el 2º curso de Artes». Os suplementos de 1594 (ff. 105-108) só cobrem entradas de 1592-93.
- `deh-luis-pinheiro` → **Coimbra**, 1637, alta. Lus. 44 II, f. 581 (img. 0580v-0581.jpg), n.º 327,
  secção «Noviços» que fecha o Colégio de Coimbra: «Fr. Luiz Pinheiro de Esqueira, Bispado de Coimbra,
  idade 15 annos». (A cota de Dehergne, f. 612v, é já do catálogo de 1642.)

**Negativos documentados (3):**
- `deh-antonio-de-torres` (E. 1620): ausente do T1 de 1622 (Lus. 44 II, ff. 383-404, leitura integral
  + índice coevo f. 404v). Hipótese: entrada no Oriente (Goa/Macau); Dehergne não dá cota portuguesa.
- `deh-antonio-lopes-senior` (E. 1631): ausente do catálogo de 1633 (Lus. 44 II, ff. 481-511),
  incluindo as três listas de noviços. Dehergne cita só JS 25, 161. Hipótese: entrada no Oriente.
- `deh-jose-simoes` (E. 28-VIII-1694): sem «Simões» no T1 de 1696 (Lus. 46, ff. 319-349); o único
  bloco ilegível é o n.º 550-553 (f. 342). Dehergne cita JS 134, 435. Acção: pedir scan do f. 342.

**Bloqueados (cotas em volumes ausentes do SSD):** bento-de-matos (Lus. 6), miguel-soares (Lus. 19),
bento-de-gois (Lus. 25), joao-de-borgia-kouo (Lus. 24), manuel-ferreira e manuel-osorio-ii (Lus. 29),
francisco-rodrigues (Lus. 13/15), luis-de-carvalho-i/ii e manuel-oliveira (Lus. 49),
inacio-de-sousa (Lus. 48).

**Índice após o lote:** 145 pessoas (55 alta · 41 média · 9 baixa · 40 não determinado).
