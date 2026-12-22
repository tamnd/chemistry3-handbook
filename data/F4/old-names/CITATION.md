# Citation

PubChem, National Center for Biotechnology Information, U.S. National Library of Medicine, the part "Names and Identifiers" of thirty-one compound records, read on 2026-12-23. The book reference is `pubchem2026`. The page of a record is `https://pubchem.ncbi.nlm.nih.gov/compound/` with the number of the column `pubchem` at the end.

## Files

`extract/names.csv` has thirty rows, one for each old name, and all of them are right.

| Column | What it holds |
| --- | --- |
| `no` | the number in the lab |
| `old_name` | the name in daily use |
| `systematic_name` | the systematic name as Chapters 5 to 10 of this volume build it |
| `formula` | the molecular formula |
| `smiles` | the line of the record |
| `inchikey` | the InChIKey of the record |
| `pubchem` | the number of the record |
| `seen_in` | one place where people meet the substance |

`extract/lab-table.csv` is the table of the lab `lab:rin-thirty`. **Two of its rows are wrong on purpose**, and the lab asks the reader to find them. Row 13 has the systematic name, the formula and the key of carvacrol in the place of thymol. Row 25 has the systematic name of citric acid without *2-hydroxy*. Do not use this file for anything else.

## How it was made

A program took the formula, the line and the key from the records. The systematic names are ours. The program OPSIN 2.10.0 read each of them and gave back a structure, and its key is the key of the row, also for the two wrong names. `fetch.py` compares both tables with the records again, and it looks for the old name in each record. `fetch.py --check` counts the atoms of each line and tests that exactly the two rows named above are wrong. No person has compared the table with the records yet.

## Uncertainty

- Nothing here is measured. A row of `names.csv` can be wrong only by a slip or by a wrong record.
- The records are those without a hand. Menthol from peppermint, camphor from the tree and tartaric acid from grapes have records of their own, with the same first part of the key and a different second part.
- The systematic name is not always the one that a register prefers. PubChem, for example, gives *anisole* as its own systematic name for methoxybenzene.
- A record can change. Then its checksum changes too, and the comparison decides.
