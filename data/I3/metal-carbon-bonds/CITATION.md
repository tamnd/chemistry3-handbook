# Citation

- Methyllithium with an amine at 153 K, record [4066277](https://www.crystallography.net/cod/4066277.html): I. Kamps, B. Neumann, H.-G. Stammler, N. W. Mitzel, *Organometallics* **29**, 2010, 4746, [doi 10.1021/om1003804](https://doi.org/10.1021/om1003804).
- Dimethylzinc at 200 K, record [1543060](https://www.crystallography.net/cod/1543060.html), and diethylzinc at 100 K, record [1543059](https://www.crystallography.net/cod/1543059.html): J. Bacsa, F. Hanke, S. Hindley, R. Odedra, G. R. Darling, A. C. Jones, A. Steiner, *Angewandte Chemie International Edition* **50**, 2011, 11685, [doi 10.1002/anie.201105099](https://doi.org/10.1002/anie.201105099).
- Tetramethyllead at 150 K, record [2202247](https://www.crystallography.net/cod/2202247.html): H. Fleischer, S. Parsons, C. R. Pulham, *Acta Crystallographica E* **59**, 2003, m11 to m13, [doi 10.1107/S1600536802022201](https://doi.org/10.1107/S1600536802022201).
- Decacarbonyldimanganese at 100 K, record [2103865](https://www.crystallography.net/cod/2103865.html): L. J. Farrugia, P. R. Mallinson, B. Stewart, *Acta Crystallographica B* **59**, 2003, 234 to 247.
- Counts of particles: M. Winokur, thesis, California Institute of Technology, 1969, Table I, [thesis.caltech.edu/9569](https://thesis.caltech.edu/9569/).
- Constants of the change of places: M. Cascella, S. L. Bore, O. Eisenstein, *Chemical Science* **16**, 2025, 8196 to 8216, Table 1, [doi 10.1039/d5sc01078k](https://doi.org/10.1039/d5sc01078k).
- Radii: B. Cordero and others, *Dalton Transactions*, 2008, 2832 to 2838.

## Files

| File | What it holds |
| --- | --- |
| `extract/bonds.csv` | for each record: the shortest and the longest distance from the metal to carbon in pm, how many there are, and the sum of the two radii |
| `extract/cube.csv` | the places of the atoms of one cube of methyllithium in pm, for the figures |
| `extract/association.csv` | how many formulas RMgX one particle holds in the mean. This table was typed |
| `extract/constants.csv` | the constant as it is printed. This table was typed |
| `typed-again/` | the two typed tables a second time, read out of the text of the sources by a program |

## Uncertainty

- `constants.csv` holds the constant for R2Mg + MgX2 to 2 RMgX, as the source prints it. The chapter uses the other direction. Its constant is 1 divided by this number.
- Where the source gives a range, the table has the middle of it, and half of the range as the error.
- The constants come from different laboratories and methods. For the same mixture they differ by a factor of 3 and more.
- The particles were counted in a boiling solution or near room temperature, by different people. The column `at` says which.
- In dimethylzinc each carbon atom has two places in the crystal, each used half of the time. The paper gives 192.9 pm with an error of 0.6 pm.
- No person has compared the typed tables with the printed pages. A program did it with the text of the pages.
- The five crystals were measured at different temperatures, and so a difference of 1 pm between two of them says nothing.
