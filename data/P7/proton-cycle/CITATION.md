# Citation

Ryosuke Jinnouchi, Ferenc Karsai and Georg Kresse, *Correction: Absolute standard hydrogen electrode potential and redox potentials of atoms and molecules: machine learning aided first principles calculations*, Chemical Science 2025, 16, 10061-10062, <https://doi.org/10.1039/d5sc90103k>. The first paper is <https://doi.org/10.1039/d4sc03378g>.

The book references are `jinnouchi2025a` for the correction, with the table, and `jinnouchi2025` for the first paper.

## What it is

Table 1 of the correction: one round trip of hydrogen through empty space, by six ways of computing and by experiment. Half a molecule splits, the atom loses its electron, and the proton goes into water. The first paper had a logarithm to the base ten in the place of the natural one, and its values of the last two columns are wrong by about 0.1 eV. Do not use them.

## Files

| File | What it holds |
| --- | --- |
| `extract/table-1.csv` | `way` as in the paper (MLFF is a force field that a machine learned, Exp. is experiment); `at_E_eV`, the energy that splits one molecule; `at_G_eV`, the Gibbs energy of it; `ion_G_eV`, the step from the atom to the proton; `proton_eV`, the way of the proton into the water through its surface; `electrode_V`, the hydrogen electrode with the minus sign of the paper; and the errors that the paper gives |

The book leaves out `at_E_eV` and prints the last column without its minus sign.

## Two readings

A program took the 49 numbers from the text of the article, and `fetch.py` takes them again and compares. No person has compared them with the printed page yet.

## Uncertainty

- The errors of the computed rows are two standard deviations of the simulation, from 0.05 to 0.09 eV. They do not hold the error of the method itself, and that is the point of the lab.
- The row of experiment has 0.02 eV. Its values are those that the paper takes from an older recommendation, which we did not open.
- The sums of the printed digits meet the last column within 0.01 V, because each number is rounded.
