# Citation

- UniProt, entry P00698, "Lysozyme C" of the chicken (*Gallus gallus*), entry version 253 of 4 November 2026, sequence version 1, <https://rest.uniprot.org/uniprotkb/P00698.txt>. The reference of the book is `uniprotlysozyme2026`.
- The pKa values in `fetch.py` are those of a chain in Volume B1, Chapter 3. The references of the book are `thurlkill2006` and, for arginine, `wikipediaproteinogenic2026`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/letters.csv` | letters 19 to 147 of the entry | the place in the finished chain, the letter and the short name of each of the 129 amino acids |

The entry has 147 letters. The first 18 are a signal that the cell cuts off, so the finished chain begins with K at letter 19, and this is place 1 of the table. The entry names four S-S bonds, and they join all eight C.

## Uncertainty

The entry lists some places where one early work has another letter, for example D for N at letter 121. The table has the letters that the entry gives as its sequence. The charge that the lab computes from it is much less certain. The pKa values are those of short chains in water, and in a folded protein a value can lie one unit or more away. The zero of the lab is at 10.72 and the measured one is at 11.35.
