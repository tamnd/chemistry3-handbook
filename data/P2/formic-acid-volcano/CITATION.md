# Citation

M. Suvarna, R. Laplaza, R. Graux, N. López, C. Corminboeuf, K. Jorner and J. Pérez-Ramírez, "SPOCK Tool for Constructing Empirical Volcano Diagrams from Catalytic Data", *ACS Catalysis* **15**, 7296-7307 (2025). doi:[10.1021/acscatal.5c00412](https://doi.org/10.1021/acscatal.5c00412). Data: [github.com/lcmd-epfl/spock](https://github.com/lcmd-epfl/spock).

The measurements are from W. J. M. Rootsaert and W. M. H. Sachtler, "Interaction of formic acid vapour with tungsten", *Zeitschrift für Physikalische Chemie* **26**, 16-26 (1960). We did not read this paper.

The book reference is `suvarna2025` in `refs/suvarna2025.yaml`.

## What was measured

Vapour of formic acid falls apart on a metal into carbon dioxide and hydrogen. For each of twelve metals the temperature was found at which the reaction has one fixed rate. A low temperature means a good catalyst. On the way the acid sits on the metal much as in a salt, the formate of the metal. The heat of formation of this salt is taken as a measure of how strongly the metal holds the acid.

## Files

`extract/volcano.csv`: the metal, the heat that is given out when its formate forms (kJ/mol) and the temperature (K), from the file with the names of the metals. The last two columns are the same point from a second reading of the graph.

## Uncertainty

- The numbers were read from a printed graph. The two readings differ by at most 1.2 K and 1.6 kJ/mol; `fetch.py --check` prints the values.
- The heat belongs to the solid salt and not to the acid on the surface. It is a measure, not the quantity itself.
- The value of the fixed rate is not in the data files.
- The paper of 2025 speaks once of the synthesis of formic acid. The title of the paper of 1960 and its method, vapour of the acid on a metal, speak of the acid falling apart, and so does this book.
