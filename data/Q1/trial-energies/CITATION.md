# Citation

Computed for Chemistry 3.0 with numpy and scipy by the program `fetch.py` in this folder. Nothing was measured, and nothing was downloaded. The energies of the matrices come from the function `eigh`, described at <https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.eigh.html>. Cite the set as "trial energies, Chemistry 3.0, data set trial-energies".

## What the numbers are

Two series of energies from trial functions. Each one comes down to a right value that is known.

`extract/bells.csv` has the hydrogen atom with a nucleus at rest. The trial function is a sum of one to six normalized bells $\mathrm{e}^{-gr^2}$ around the nucleus, with $r$ in bohr. All exponents and all coefficients are the best ones. The right energy is −0.5 hartree.

| Column | What it holds |
| --- | --- |
| `bells` | How many bells the sum has |
| `energy_hartree` | The average energy |
| `error_hartree` | The energy minus the right one |
| `density_at_nucleus` | The density at the nucleus, over the right one, $1/\pi$ per cubic bohr |
| `exponents` | The exponents $g$, separated by spaces |
| `coefficients` | The coefficients of the normalized bells, in the same order |

`extract/sines.csv` has an electron in a box with hard walls. The floor of the right half is higher by two times the lowest level of the flat box. The trial function is a mixture of the first sines of the flat box. All energies are in units of the lowest level of the flat box. The right value is 1.765821.

| Column | What it holds |
| --- | --- |
| `sines` | How many sines the mixture has |
| `energy` | The lowest energy of the matrix |
| `error` | This energy minus the right one |
| `second_energy` | The second energy of the matrix. The right one is 5.170095 |

## Uncertainty

The numbers have no error of measurement. The last digit is rounded. The best exponents of the bells come from a search, and each is right to about four digits. The energy hardly depends on them, because it is at a lowest place.
