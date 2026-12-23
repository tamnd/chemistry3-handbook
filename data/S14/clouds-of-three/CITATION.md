# Citation

Calculated for Chemistry 3.0 with PySCF 2.15.1. The program is described in Qiming Sun and others, "PySCF: the Python-based simulations of chemistry framework", *WIREs Computational Molecular Science* **8**, e1340 (2018). doi:[10.1002/wcms.1340](https://doi.org/10.1002/wcms.1340). Address of the program: <https://pyscf.org>.

The distances of the nuclei are the measured bond lengths in the gas, 109.8 pm for N₂, 120.8 pm for O₂ and 116.2 pm for each bond of CO₂, from `data/P1/bond-lengths-18` (`nistgeometry2022`).

## What the numbers are

The clouds of all electrons of one molecule of N₂, of O₂ and of CO₂, each on a cut through all nuclei. Method: density functional B3LYP. Basis: aug-cc-pVTZ. O₂ has two single electrons, as the real molecule has.

## Files

The source is a calculation, so `SHA256SUMS` has the checksum of the program package that made it, as the Python Package Index gives it.

`extract/n2-cloud.csv`, `extract/o2-cloud.csv` and `extract/co2-cloud.csv`:

| Column | What it holds |
| --- | --- |
| `z_pm` | The place along the line through the nuclei. Zero is in the middle of the molecule, so it is at the C nucleus in CO₂ |
| `x_pm` | The distance from this line |
| `cloud_e_per_nm3` | The cloud, in electrons for each cubic nanometre |

`extract/totals.csv` has for each molecule the number of electrons, the electrons that are farther than 40 pm from all nuclei, and the cloud in the middle of the bond with the two density functionals B3LYP and PBE.

## Uncertainty

- The two density functionals agree within 1.1 percent in the middle of the bond. This compares one calculation with another one, and not with a measurement.
- `fetch.py --check` adds up the table outside balls of 40 pm around the nuclei, and compares it with the finer grid of PySCF. The two agree within 0.3 electrons. The cloud is steep at the edge of the balls, and this sets the limit.
- The basis is made of smooth functions, and a real cloud has a sharp point at each nucleus.
