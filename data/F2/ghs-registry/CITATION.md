# Citation

*The substances of Chemistry 3.0 and their hazard classes*, a table made from the folder `substances/` of the repository `tamnd/chemistry3-handbook` at the commit `0a94e9d` (<https://github.com/tamnd/chemistry3-handbook/tree/0a94e9de583a0ff0e10a3df3c809c0de4661f28c/substances>). The classes in that folder are those of Annex VI of Regulation (EC) No 1272/2008, consolidated version of 1 July 2026. They are in the law, <https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02008R1272-20260701>. The book reference is `clp2026`.

## File

`extract/registry.csv` has one row for each of the 262 substances that the series used on 2026-12-23.

| Column | What it holds |
| --- | --- |
| `id`, `name` | the name in the registry and the English name |
| `kind` | `molecular`, `ionic`, `ion`, `metal`, `network` or `polymer` |
| `entry` | the index number of the entry in Annex VI, or `none` |
| `signal` | `danger` or `warning`; empty without an entry |
| `pictograms` | the codes GHS01 to GHS09, with a space between them |
| `statements` | the codes of the hazard statements |

## Uncertainty

- The list is a choice. These are the substances that the authors of a chemistry course needed, and not a sample of all chemicals.
- `none` means that no entry with this name and CAS number was found in the annex on 2026-12-22. It does not mean that the substance has no hazard. A supplier has to judge it, and the judgement stands in another place.
- The annex has the least that a supplier must print. A label can have more on it.
- Programs took the entries out of the annex. No person has compared the 108 rows with it yet.
