# Citation

- **The energies** are still to come. They are computed for Chemistry 3.0 by the program `fetch.py` in this folder, with PySCF 2.15.1, <https://doi.org/10.1063/5.0337441>. The D4 part of B3LYP-D4 is from the program dftd4.
- **The shape of the pair** is number 2 of the set S22, from the collection GMTKN55, Goerigk and others 2017, <https://doi.org/10.1039/c7cp04913g>, file <https://github.com/grimme-lab/GMTKN55>.
- **The reference value** that the text compares with, 4.989 kcal/mol or 20.9 kJ/mol, is from the same folder. It is a computed value by CCSD(T) at the limit of large sets, from Marshall, Burns and Sherrill 2011, <https://doi.org/10.1063/1.3659142>.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/shape.csv` | The places of the six atoms in ångström, and the molecule to which each belongs |

## Uncertainty

- The two molecules keep the shape that they have in the pair. The small energy for bending them back is not in the numbers.
- The places of the atoms are printed as they stand in the file of the collection. The shape is a computed one and no measured one.
