# How to register changes in `jesuita-entrada`

In November 2026 the list of persons without `jesuita-entrada` was reviewed and
many cases were solved. This document explains how to record the outcome in the
Kleio sources (`sources/dehergne-*.cli`) while keeping a record of what the
original Répertoire said — or omitted.

## General rules

1. **Edit only the `n$` record of the person** — the line
   `n$Name/id=deh-<id>`. Never edit the attached
   `referido$…/id=deh-<id>-refN` records: they are separate entities with
   their own ids.
2. **Keep the original value after `%`**: `New%Original`. The new value comes
   first.
3. **Update the date** to the one determined in the ficha whenever the ficha
   is more precise than the original. Dates are written `AAAAMMDD`
   (incomplete dates are zero-padded, e.g. `16780000`).
4. **Wikidata**: after `#`, write ` @wikidata:Q…` for the new place; when
   correcting Dehergne, remove the old id.
5. **The justification** goes in `/obs="""…"""`, copied from the
   "Decisão (resumo para o .cli)" section of
   `inferences/portugal-no-entry/<id>.md` (or of the corresponding vault note).
   Do **not** cite PHA document/page numbers in the `obs` (they are meaningless
   outside this computer): cite the printed work instead — volume, folio and
   page, e.g. `ARSI Lus. 46, f. 8v, n.º 237`, `Documenta Indica IX, p. 479`.
6. A `#` comment cannot contain `/`; if it must, quote the text. The `obs`
   text is already inside triple quotes, so it may contain `/`.
7. The `obs` text is written on the line(s) following the attribute, indented
   like it, and closed by `"""`.

## 1. The place of entry could not be determined

Keep `?` and add the comment `#não determinado 2026-11-26` **before the date**:

    ls$jesuita-entrada/?#não determinado 2026-11-26/1740

If the record has no `jesuita-entrada` at all, create it (without a date):

    ls$jesuita-entrada/?#não determinado 2026-11-26

## 2. The original had `?` and the place was determined

Replace `?` by the place, keep `?` after `%`, update the date when the ficha is
more precise, add the wikidata id and the obs:

    n$António Pais/id=deh-antonio-pais
       ls$nacionalidade/Portugal
       ls$jesuita-estatuto/Frade Coadjutor
       ls$nome/António Paez
       ls$nascimento/Toreguia#?ILOC/15360000#?
       ls$estadia/Goa# @wikidata:Q1171/15650000
       ls$jesuita-entrada/Goa%?# @wikidata:Q1171/15650400/obs="""
       Decisão: entrada em Goa (Índia), Abril de 1565; confiança alta. O catálogo de Goa
       de Dez. 1565 (Documenta Indica VI:p.627) lista «Antonio Paez, enfermeiro, de 18
       annos» na secção «Que não tem votos» — em Goa, ainda sem votos, com 18 anos (nasc.
       c. 1547; o «1536» de Dehergne é leitura duvidosa), o que situa a entrada em Goa em
       Abril de 1565 (Dehergne: «E. avril 1565», Goa 24, 72v). Confirmação do percurso:
       irmão em Goa a 13‑XII‑1567 (DI VII:p.411); na missão da China em Dez. 1574 (DI
       IX:p.479) e a 23‑I‑1576, secção «11. China» (DI X:p.505)"""

## 3. Correcting the information given by Dehergne

Change the value to the new place, keep the original after `%`, put the new
wikidata id (removing the old one) and the obs:

    ls$jesuita-entrada/Coimbra%Portugal# @wikidata:Q45412/1678/obs="""
    Coimbra (Noviciado de Coimbra), 1678; confiança alta. Pfister (n.º 158, citando
    Franco, Synopsis, p. 372) dá o noviciado de Coimbra em 1678; o catálogo de 1681 (ARSI
    Lus. 46, f. 60, n.º 178) e a carta de Coimbra de 6‑I‑1681 (ARSI FG 757, n.º 22, citada
    por Brockey 2008, p. 470 n. 53) confirmam a casa."""

## 4. The record had no `jesuita-entrada`

Create a new line right after `ls$jesuita-estatuto` — value + wikidata + date +
obs, without `%` (there is no original value):

    n$Domingos Pereira/id=deh-domingos-pereira/obs=dois Coadjutores com este nome
       ls$nacionalidade/Portugal
       ls$jesuita-estatuto/Frade Coadjutor
       ls$jesuita-entrada/Évora# @wikidata:Q179948/16021112/obs="""
       Évora (Noviciado de Évora), 12‑XI‑1602; confiança alta. O Catalogus Primus de Abril
       de 1603 (ARSI Lus. 44 I, f. 190v, n.º 476) diz: «H. Domingos perera, natural de
       Alvito, arcebispado de Évora, entrou em Évora por estudante a 12 de Novembro de
       1602, tendo 16 anos, 6 meses de Companhia» — o apelido lê‑se «perera» (Pereira). A
       cota de Dehergne «Lus. 44 I, 200» (f. 200) é o catálogo da Casa de S. Antão e não
       tem o nome."""
       ls$morte/China (rio Coam [Yang-tseu-kiang?])# @wikidata:Q148/16671203
       ls$dehergne/616/obs=…

## Notes

- A person with two entries (e.g. Bento de Góis, 1584 and 1588; Luís Pinheiro,
  1637 and 1645) gets each line annotated separately. A re-entry whose place
  is unknown keeps `?` with a short `#` comment
  (e.g. `ls$jesuita-entrada/?/16450000#re-entrada; lugar não indicado`).
- Cases of medium confidence are marked in the obs with **provável**
  (e.g. "confiança média — provável"), matching the yellow status of the list.
- The Portuguese text of the `obs` is the .cli content taken from the fichas;
  only this document's explanatory text is in English.
