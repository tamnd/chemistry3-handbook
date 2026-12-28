# Citation

No source for the counts: we counted. `fetch.py` makes each total from the group number of the metal, the list of its neighbours and the charge. Anybody can run the program again: <https://github.com/tamnd/chemistry3-handbook/blob/main/data/I3/fifty-complexes/fetch.py>.

## Files

| File | What it holds |
| --- | --- |
| `extract/complexes.csv` | fifty complexes: the neighbours of one metal, the total with neutral pieces, the oxidation number, the d electrons, the total with ions, and a word for the reason if the total is not 18. The column `place` says where Chapter 2 of I3 counts the complex: `row` in the opening, `text` in an example, `forty` in the data lab |
| `extract/clusters.csv` | six molecules with two to six metal atoms: the electrons without bonds between metals, the bonds that the sum gives, and the edges of the shape |

## Uncertainty

- The totals are exact, because they follow from a rule. The program makes each one in two ways.
- The two ways cannot find a wrong formula. The list of neighbours was typed once, and no person has compared it with the first papers.
- The oxidation number of a carbene complex depends on the way of the count. A carbene of Fischer and the carbene of the two ruthenium complexes are neutral here, a carbene of Schrock has the charge 2−.
- The centre of methylcobalamin has the charge 1+, because the arm of the molecule carries a phosphate with a charge of 1−.
- The words in `why_not_18` are short and rough. Several reasons can hold for one complex, and the chapter discusses them.
- We chose the list for a book about the rule. The share of complexes with 18 electrons in it says nothing about all complexes.
- For the sum of `clusters.csv` a bond between two metals is a line in a count. Computations find no direct bond in some of these molecules.
