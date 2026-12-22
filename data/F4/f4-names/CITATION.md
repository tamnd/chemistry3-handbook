# Citation

PubChem, National Center for Biotechnology Information, U.S. National Library of Medicine, the part "Names and Identifiers" of sixty compound records, read on 2026-12-23. The book reference is `pubchem2026`. The page of a record is `https://pubchem.ncbi.nlm.nih.gov/compound/` with the number of the column `pubchem` at the end.

## File

`extract/substances.csv` has sixty rows, the substances of the milestone of volume F4. Rows 1 to 20 are mostly without carbon, 21 to 24 are complexes, and 25 to 60 are organic.

| Column | What it holds |
| --- | --- |
| `no` | the number of the substance in the plan of the volume |
| `name` | the systematic name of this volume, or the name in use where the systematic one helps nobody |
| `everyday_name` | another name in use, or `nan` |
| `formula` | the formula as the volume writes it, with `*` before the waters of a crystal |
| `smiles` | the line of the record |
| `inchikey` | the InChIKey of the record |
| `cas` | the CAS number, as the record quotes it |
| `pubchem` | the number of the record |
| `use` | one use or one place where you meet it, after the description in the record, or `nan` where the record names none |

## How it was made

A program took the line and the key from the records and wrote the rows. It compared the formula and the CAS number of the plan of the volume with the same records. `fetch.py` does the comparison again, and it also tests the check digit of each CAS number and counts the atoms of each line. No person has compared the table with the records yet.

## Uncertainty

- Nothing here is measured. A row can be wrong only by a slip or by a wrong record.
- For iron(III) oxide, titanium dioxide, Prussian blue and the complexes, a line of SMILES is a makeshift. It counts the atoms and the charges, but the substance has no such molecule.
- Cisplatin has the same InChIKey as the substance with the two chlorides on opposite sides. The CAS number tells them apart.
- Some substances have more than one CAS number in their record. The first number in the record of glucose, 9001-37-0, belongs to an enzyme.
- A record can change. Then its checksum changes too, and the comparison decides.
