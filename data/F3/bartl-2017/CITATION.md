# Citation

G. Bartl, P. Becker, B. Beckhoff and co-authors, "A new 28Si single crystal: counting the atoms for the new kilogram definition", *Metrologia* 54, 693-715 (2017), <https://doi.org/10.1088/1681-7575/aa7820>. It was read on the page of the journal.

## Files

| File | What it holds |
| --- | --- |
| `extract/spheres.csv` | for two spheres of silicon-28, one of them measured in two laboratories: the molar mass, the edge of the cell, the volume, the mass, the density and the Avogadro constant, each with its standard uncertainty |
| `extract/budget.csv` | the relative standard uncertainty of each part in parts per billion, and the total |
| `extract/avogadro.csv` | nine values of the Avogadro constant, from silicon spheres, from Kibble balances and from the adjustment of 2014 |

The volume and the mass are those of the silicon without its surface layer.

The numbers were copied from the tables of the page. `fetch.py DIR` gets the page and finds each of them in a cell of a table. `fetch.py --check` computes the density from mass and volume, the Avogadro constant from molar mass, edge and density, and the total of each budget from its parts. All agree with the printed ones within the rounding, except the two misfits below.

## Uncertainty

- Every number has its own standard uncertainty in the paper, and the extract has it beside the value.
- Molar mass and cell edge of the sphere Si28kg01a are the same numbers in two columns, so the two results for this sphere are not independent.
- Two misfits: the six printed parts of the sphere Si28kg01b add as squares to 13.8 and the paper prints 14.0; for Si28kg01a at the PTB they give 14.0 and the paper prints 14.1. The value of the LNE has an uncertainty of 0.00000035 in 6.02214052, which is 58 parts per billion, and the paper prints 57. The extract has the printed numbers.
- The rows of `avogadro.csv` share parts of their work. The paper gives the correlations, and the extract does not have them.
