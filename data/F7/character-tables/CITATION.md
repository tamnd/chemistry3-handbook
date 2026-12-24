# Citation

Own calculation, so there is no source to fetch. The tables come from `figs/F7/_f7_groups.py` of this repository, <https://github.com/tamnd/chemistry3-handbook>. That program builds each group from one to four moves, finds its classes, and tests the length of the rows and the right angles between them.

## Files

| File | What it holds |
| --- | --- |
| `extract/character-tables.csv` | `group`: the point group. `row`: the row of its table. `class`: the class of moves, with `s` for a mirror. `moves_in_class`: how many moves are in the class. `character`: the character, with six digits |

## Check

The source is a calculation, so `SHA256SUMS` has the checksum of the program in this folder.

`python fetch.py --check` computes the tables again, compares them with the file, and tests that each row has the length one and that two rows give zero.

## Uncertainty

None from a measurement. The names of the rows depend on the choice of axes, which stands at the head of `_f7_groups.py`: many books exchange B1 and B2 of C2v.
