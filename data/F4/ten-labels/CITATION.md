# Citation

PubChem, National Center for Biotechnology Information, U.S. National Library of Medicine, the part "Names and Identifiers" of ten compound records, read on 2026-12-23. The book reference is `pubchem2026`. The page of a record is `https://pubchem.ncbi.nlm.nih.gov/compound/` with the number of the column `pubchem` at the end.

## File

`extract/words.csv` has ten rows. Each word stands on lists of ingredients of creams, sweets and mouthwash.

| Column | What it holds |
| --- | --- |
| `no` | the number of the word in the lab `grp-ingredients` |
| `word` | the word as it stands on a list, and as the record quotes it |
| `name` | the systematic name of the record |
| `formula` | the formula of the record |
| `smiles` | the line of the record |
| `pubchem` | the number of the record |
| `tells` | what the ending of the word says about the groups of the molecule: `true`, `false` or `nothing` |

## How it was made

We chose the ten words so that each kind of answer comes up. So the shares of the ten are no measure of real lists. A program took the names, the formulas and the lines from the records. `fetch.py` compares them again, and it works out the last column from the ending of the word and from the line. No person has compared the table with the records yet.

## Uncertainty

- Nothing here is measured. A row can be wrong only by a slip or by a wrong record.
- The word "tells" follows a rule of our own. An ending counts only if it is one of the endings of the chapter: alcohol, -ol, acetate, -one, acid. A reader who knows that *paraben* means an ester sees more than this rule.
- A record can change. Then its checksum changes too, and the comparison decides.
