# Citation

Computed for Chemistry 3.0 with the standard library of Python by the program `fetch.py` in this folder. Nothing was measured, and nothing was downloaded. So the program is the source, and `SHA256SUMS` has its checksum too.

## What the numbers are

The method of Hartree and Fock with two functions, one at each nucleus. Each function is the mixture of three bells that comes closest to $\mathrm{e}^{-\zeta r}$ (this set has the name STO-3G, see <https://en.wikipedia.org/wiki/STO-nG_basis_sets>, book reference `wikipediastong2026` in `refs/wikipediastong2026.yaml`). The exponents $\zeta$ are 1.24 for hydrogen and 2.0925 for helium.

`extract/cards.csv` has the integrals, in hartree.

| Column | What it holds |
| --- | --- |
| `molecule` | HeH+, H2 or He2++. In HeH+ the function 1 is at the helium nucleus |
| `distance_bohr` | The distance of the nuclei |
| `integral` | S is the overlap (no unit), T the energy of motion, H the energy of motion with the pull of both nuclei, and `11\|22` is the push of the cloud 11 on the cloud 22 |
| `value_hartree` | The number |

`extract/rounds.csv` has the rounds of the self-consistent calculation for HeH+ from five starts.

| Column | What it holds |
| --- | --- |
| `figures_of_the_card` | `all`: the card with all its digits. `four`: the card rounded to four decimals, as the chapter prints it |
| `start` | The density of the first round |
| `round` | The number of the round |
| `P11`, `P12`, `P22` | The density with which the round starts |
| `electrons_at_helium` | $P_{11} + P_{12}S$ |
| `electronic_energy_hartree` | The energy of the electrons with this density, without the push of the nuclei |
| `level_hartree`, `ratio_c1_c2` | The lower level and the ratio of its two parts, which the round gives |

## Uncertainty

The numbers have no error of measurement. The last digit is rounded.
