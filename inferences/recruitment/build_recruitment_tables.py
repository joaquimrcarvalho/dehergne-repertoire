"""Recruitment of missionaries in the Dehergne Répertoire.

Builds the three tables requested for the study of recruitment:

  T1  nationality of vocations / missionaries by period
  T2  Portuguese novitiates as sources of missionaries, by period
  T3  missionaries from each novitiate vs. the size of the novitiate

The data extraction and classification live in ``notebooks/dehergne_util.py``
(``load_dehergne_attributes``, ``build_dehergne_person_table``,
``nationality_period_crosstab``, ``novitiate_period_crosstab`` and
``novitiate_size_summary``) so the same helpers can be used by the notebooks.
This script only orchestrates the tables and writes the report/workbook.

Definitions
-----------
Population
    All main biographical entries of the Répertoire: `groupname = 'n'` in the
    Timelink database (984 persons).  `referido$` persons are excluded.

Vocation
    A person recorded in the Répertoire, dated by the year of `jesuita-entrada`
    (first entry into the Society).  When that date is missing we fall back to
    the year of `embarque` and then to the first attested year in China; the
    number of fallbacks is reported.

Missionary in China
    A person with at least one *presence* place in China among `estadia`,
    `chegada`, `morte`, `jesuita-votos-local`, `jesuita-ordenacao-padre`,
    `residencia`, `trajeto` (and `-x` variants).  `partida` is kept as a
    separate, weaker evidence level: it gives the destination of a journey,
    not proof of arrival.

    `in_china` includes Macau (P17 = People's Republic of China).
    `in_mainland` excludes places whose name starts with Macau/Macao.
    `macau_only` = in China but never in a mainland place.

Periods
    1552-1610  foundation to the Beijing mission / death of Matteo Ricci
    1611-1644  Beijing mission to the fall of the Ming
    1645-1687  Qing consolidation to the arrival of the French Jesuits
    1688-1724  French mission to the Yongzheng expulsion
    1725-1800  suppression and aftermath

    T1A (vocations) dates by entry into the Society; T1B/T1C (missionaries)
    date by the first attested presence in China.  The two tables therefore
    answer different questions and should not be subtracted from one another.

Outputs
-------
    inferences/recruitment/recruitment_tables.xlsx
    inferences/recruitment/recruitment_report.md

Run:
    ~/venvs/timelink/bin/python inferences/recruitment/build_recruitment_tables.py

Connection overrides (Timelink backend, not direct SQLite):
    DEHERGNE_DB_NAME, DEHERGNE_DB_TYPE, DEHERGNE_DB_URL, DEHERGNE_DB_PATH
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "notebooks"))

from timelink.api.database import TimelinkDatabase  # noqa: E402

from dehergne_util import (  # noqa: E402
    DEHERGNE_NOVITIATE_ORDER,
    DEHERGNE_PERIODS_DEFAULT,
    build_dehergne_person_table,
    load_dehergne_attributes,
    nationality_period_crosstab,
    novitiate_period_crosstab,
    novitiate_size_summary,
)

# The defaults point at the project SQLite database, but the connection is
# made through Timelink and can be pointed at another backend with these
# environment variables (e.g. DEHERGNE_DB_TYPE=postgres and
# DEHERGNE_DB_URL=postgresql://...).
DB_NAME = os.environ.get("DEHERGNE_DB_NAME", "dehergne_repertoire_mbook_air")
DB_TYPE = os.environ.get("DEHERGNE_DB_TYPE", "sqlite")
DB_URL = os.environ.get("DEHERGNE_DB_URL")
DB_PATH = os.environ.get("DEHERGNE_DB_PATH", str(ROOT / "database" / "sqlite"))
WIKIDATA = ROOT / "inferences" / "wikidata-references" / "locations_wikidata_info.xlsx"
OUTDIR = ROOT / "inferences" / "recruitment"

# Edit this to change the periodisation.  Each entry is
# (label, first_year, last_year); None means open-ended.
PERIODS = DEHERGNE_PERIODS_DEFAULT


def add_title(df: pd.DataFrame, title: str, note: str = "") -> pd.DataFrame:
    head = pd.DataFrame([[title], [note], [""]], columns=[""])
    return pd.concat([head, df.reset_index()], ignore_index=True)


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db = TimelinkDatabase(
        db_name=DB_NAME,
        db_type=DB_TYPE,
        db_url=DB_URL,
        db_path=None if DB_URL else DB_PATH,
    )
    attributes = load_dehergne_attributes(db)
    persons = build_dehergne_person_table(
        attributes, wikidata_file=WIKIDATA, periods=PERIODS
    )

    t1a = nationality_period_crosstab(persons, "per_voc", periods=PERIODS)
    t1b = nationality_period_crosstab(
        persons[persons.in_china], "per_china", periods=PERIODS
    )
    t1b2 = nationality_period_crosstab(
        persons[persons.partida_only], "per_china_broad", periods=PERIODS
    )
    t1c = nationality_period_crosstab(
        persons[persons.in_mainland], "per_china", periods=PERIODS
    )

    pt = persons[persons.nacionalidade == "Portugal"].copy()
    t2a = novitiate_period_crosstab(pt, periods=PERIODS)
    t2b = novitiate_period_crosstab(pt[pt.in_china], periods=PERIODS)
    t2c = novitiate_period_crosstab(
        persons[persons.nov.isin(DEHERGNE_NOVITIATE_ORDER[:4])],
        periods=PERIODS,
    )
    t3 = novitiate_size_summary(persons)

    summary = pd.DataFrame({
        "indicador": [
            "Entradas principais (groupname='n')",
            "Com nacionalidade registada",
            "Portugal (nacionalidade)",
            "Portugal / total",
            "Com presença confirmada na China (inclui Macau)",
            "Com presença na China, incluindo 'partida' sem chegada",
            "Só 'partida' para a China (por confirmar)",
            "Portugal na China confirmada / Portugal",
            "Portugal na China confirmada / total confirmado",
            "Com presença confirmada na China continental",
            "Portugal continental / Portugal",
            "Só Macau (confirmado)",
            "Portugal só Macau",
            "Sem presença confirmada na China",
            "Sem qualquer evidência de China (nem 'partida')",
            "Portugal sem presença confirmada na China",
            "Sem nacionalidade",
            "Sem data para o período de vocação",
        ],
        "valor": [
            len(persons),
            int((persons.nacionalidade != "(sem nacionalidade)").sum()),
            len(pt),
            f"{len(pt) / len(persons) * 100:.1f}%",
            int(persons.in_china.sum()),
            int(persons.in_china_broad.sum()),
            int(persons.partida_only.sum()),
            f"{pt.in_china.sum() / len(pt) * 100:.1f}%",
            f"{pt.in_china.sum() / persons.in_china.sum() * 100:.1f}%",
            int(persons.in_mainland.sum()),
            f"{pt.in_mainland.sum() / len(pt) * 100:.1f}%",
            int(persons.macau_only.sum()),
            int(pt.macau_only.sum()),
            int((~persons.in_china).sum()),
            int((~persons.in_china_broad).sum()),
            int((~pt.in_china).sum()),
            int((persons.nacionalidade == "(sem nacionalidade)").sum()),
            int((persons.per_voc == "Sem data").sum()),
        ],
    })

    methodology = pd.DataFrame({
        "item": [
            "População", "Vocação", "Missionário na China", "Macau",
            "Períodos", "T1A", "T1B/T1C", "T2", "T3",
            "Fonte", "Cache Wikidata", "Limitação",
        ],
        "definição": [
            "Entradas principais do Répertoire (groupname='n', 984 pessoas); exclui referido$.",
            "Pessoa datada pelo ano de jesuita-entrada; sem data, embarque; sem este, 1.ª presença na China.",
            "Presença confirmada num lugar da China (estadia, chegada, morte, votos, ordenação, residência, trajeto). 'Partida' é contada à parte (T1B2).",
            "Incluído em 'China' (P17 = People's Republic of China); 'continental' exclui topónimos Macau/Macao.",
            "1552-1610; 1611-1644; 1645-1687; 1688-1724; 1725-1800.",
            "Vocações: todos os registos, por ano de entrada na Companhia.",
            "Missionários: só os que estiveram na China, por 1.ª presença documentada.",
            "Noviciados: Coimbra, Lisboa (Santo Antão), Lisboa/Arroios, Évora; separa 'Fora de Portugal', '?' e 'Sem registo'. Dehergne só diz 'Lisboa': confirmar a instituição.",
            "Missionários por noviciado vs. entradas registadas. A dimensão real do noviciado NÃO existe na base: coluna a preencher com fontes externas.",
            "Dehergne, Répertoire des Jésuites de Chine (1973), base Timelink do projecto.",
            "inferences/wikidata-references/locations_wikidata_info.xlsx (P17).",
            "A amostra Dehergne é enviesada para a China; 'entradas registadas' é um limite inferior da dimensão do noviciado, não a sua dimensão real.",
        ],
    })

    external = pd.DataFrame([
        {"Noviciado": n, "Periodo": p, "Novicos": pd.NA, "Fonte": ""}
        for n in DEHERGNE_NOVITIATE_ORDER[:4]
        for p in [label for label, _, _ in PERIODS]
    ])

    with pd.ExcelWriter(OUTDIR / "recruitment_tables.xlsx", engine="openpyxl") as w:
        add_title(t1a, "T1A. Nacionalidade das vocações por período",
                  f"Todos os registos (n={len(persons)}), por ano de entrada na Companhia.").to_excel(w, sheet_name="T1A_vocations_all", index=False)
        add_title(t1b, "T1B. Nacionalidade dos missionários na China (inclui Macau)",
                  f"Só com presença confirmada na China (n={int(persons.in_china.sum())}), por 1.ª presença. Exclui 'partida' sem chegada.").to_excel(w, sheet_name="T1B_china", index=False)
        add_title(t1b2, "T1B2. Apenas 'partida' para a China, sem chegada/estadia documentada",
                  f"Evidência fraca (n={int(persons.partida_only.sum())}): partiram para a China, mas não há prova de chegada.").to_excel(w, sheet_name="T1B2_partida_only", index=False)
        add_title(t1c, "T1C. Nacionalidade dos missionários na China continental",
                  f"Exclui quem só esteve em Macau (n={int(persons.in_mainland.sum())}), por 1.ª presença.").to_excel(w, sheet_name="T1C_mainland", index=False)
        add_title(t2a, "T2A. Noviciados portugueses, missionários portugueses",
                  "Nacionalidade Portugal, por período de entrada.").to_excel(w, sheet_name="T2A_PT_all", index=False)
        add_title(t2b, "T2B. Noviciados portugueses, missionários portugueses na China",
                  "Nacionalidade Portugal com presença na China, por período de entrada.").to_excel(w, sheet_name="T2B_PT_china", index=False)
        add_title(t2c, "T2C. Entradas nos noviciados portugueses (todas as nacionalidades)",
                  "Todas as pessoas que entraram em Coimbra, Lisboa/Santo Antão, Arroios ou Évora.").to_excel(w, sheet_name="T2C_all_nat", index=False)
        t3.reset_index().to_excel(w, sheet_name="T3_novitiate_size", index=False)
        external.to_excel(w, sheet_name="T3_external_input", index=False)
        persons.to_excel(w, sheet_name="person_level", index=False)
        summary.to_excel(w, sheet_name="summary", index=False)
        methodology.to_excel(w, sheet_name="methodology", index=False)

    def md(df: pd.DataFrame) -> str:
        return df.to_markdown()

    n_pt = len(pt)
    n_pt_china = int(pt.in_china.sum())
    n_total_china = int(persons.in_china.sum())
    n_pt_mainland = int(pt.in_mainland.sum())
    n_total_mainland = int(persons.in_mainland.sum())
    n_pt_partida = int(pt.partida_only.sum())

    report = f"""# Recrutamento de missionários no Répertoire de Dehergne

Gerado por `build_recruitment_tables.py`. População: {len(persons)} entradas principais
(`groupname='n'`); {int((persons.nacionalidade != '(sem nacionalidade)').sum())} com nacionalidade registada.

## Decisões

- **Períodos**: 1552-1610 (fundação → Pequim/Ricci); 1611-1644 (Pequim → fim dos Ming);
  1645-1687 (Qing → chegada dos franceses); 1688-1724 (missão francesa → expulsão de Yongzheng);
  1725-1800 (supressão e depois).
- **Vocações** (T1A): todos os registos, datados pela entrada na Companhia.
- **Missionários** (T1B/T1C): só quem tem presença **confirmada** na China, datados pela 1.ª presença.
  `in_china` inclui Macau; `in_mainland` exclui Macau. Quem tem apenas `partida/China`
  (partiu, mas não há prova de chegada) é contado à parte em T1B2.
- **Portugal**: {n_pt} pessoas ({n_pt / len(persons) * 100:.1f}% do total); **{n_pt_china} na China confirmada**
  ({n_pt_china / n_total_china * 100:.1f}% dos {n_total_china} confirmados; {n_pt_china / n_pt * 100:.1f}%
  dos portugueses). Na China continental: {n_pt_mainland} ({n_pt_mainland / n_total_mainland * 100:.1f}%
  dos continentais; {n_pt_mainland / n_pt * 100:.1f}% dos portugueses). Incluindo os {n_pt_partida}
  portugueses só com `partida`: {n_pt_china + n_pt_partida} na China (versão larga).

## T1A. Nacionalidade das vocações por período (todos os registos)

A faixa 1552-1610 inclui 15 entradas anteriores a 1552 (primeira geração,
activa a partir de 1552). A coluna "Sem data" são pessoas sem data de entrada,
embarque ou primeira presença na China.

{md(t1a)}

## T1B. Nacionalidade dos missionários na China, incluindo Macau (por 1.ª presença)

Presença **confirmada**: `estadia`, `chegada`, `morte`, `jesuita-votos-local`,
`jesuita-ordenacao-padre`, `residencia`, `trajeto`. Exclui `partida` (destino de uma
jornada, não prova de chegada). Um caso com primeira presença em 1805 (Grassi) é
contado em 1725-1800.

{md(t1b)}

## T1B2. Só `partida` para a China (evidência fraca, por confirmar)

{md(t1b2)}

## T1C. Nacionalidade dos missionários na China continental (por 1.ª presença)

{md(t1c)}

## T2A. Noviciados portugueses — missionários portugueses, por período de entrada

**Nota institucional**: o Dehergne regista apenas o local "Lisboa". Em Lisboa houve
o noviciado da província (Monte Olivete) e o noviciado das missões em Arroios; o
Colégio de Santo Antão é o grande colégio, não necessariamente o noviciado. A
etiqueta "Lisboa (Santo Antão)" segue a designação pedida, mas o mapeamento
instituição↔noviciado deve ser confirmado com os catálogos.

{md(t2a)}

## T2B. Noviciados portugueses — missionários portugueses na China

{md(t2b)}

## T2C. Entradas nos noviciados portugueses (todas as nacionalidades)

{md(t2c)}

## T3. Missionários por noviciado e dimensão do noviciado

{t3.reset_index().to_markdown(index=False)}

**Atenção**: a base não contém a dimensão (número de noviços) dos noviciados. As colunas
`dimensao_noviciado_externa` e `missionarios_por_100_novicos` têm de ser preenchidas com
fontes externas (catálogos da Assistência Portuguesa, visitas, etc.). `entradas_registadas`
é apenas o número de pessoas que o Dehergne regista para cada noviciado — um limite inferior,
não a dimensão do noviciado.

## Resumo

{md(summary)}

## Metodologia

{md(methodology)}
"""
    (OUTDIR / "recruitment_report.md").write_text(report, encoding="utf-8")

    print("Escrito:", OUTDIR / "recruitment_tables.xlsx")
    print("Escrito:", OUTDIR / "recruitment_report.md")
    print(summary.to_string(index=False))
    print("\nT1A\n", t1a.to_string())
    print("\nT1B\n", t1b.to_string())
    print("\nT2A\n", t2a.to_string())
    print("\nT3\n", t3.to_string())


if __name__ == "__main__":
    main()
