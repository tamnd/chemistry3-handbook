# Citation

Calculated for Chemistry 3.0 with PySCF 2.15.1. The program is described in Qiming Sun and others, "PySCF: the Python-based simulations of chemistry framework", *WIREs Computational Molecular Science* **8**, e1340 (2018). doi:[10.1002/wcms.1340](https://doi.org/10.1002/wcms.1340). Address of the program: <https://pyscf.org>.

The distance of the nuclei is the measured bond length, 74.144 pm, from the NIST Chemistry WebBook (`linstrom2026` in `refs/linstrom2026.yaml`).

## What the numbers are

The cloud of the electrons of a hydrogen molecule on a cut through both nuclei, and the same cloud less the clouds of two single hydrogen atoms at the same places. Method: coupled cluster with singles and doubles, which has every arrangement of two electrons in the basis aug-cc-pVTZ.

## Files

The source is a calculation, so `SHA256SUMS` has the checksum of the program package that made it, as the Python Package Index gives it.

| Column | What it holds |
| --- | --- |
| `z_pm` | The place along the line through the nuclei. The nuclei are at -37.07 and 37.07 pm |
| `x_pm` | The distance from this line |
| `molecule_e_per_nm3` | The cloud of the molecule, in electrons for each cubic nanometre |
| `change_e_per_nm3` | The cloud of the molecule less the clouds of the two atoms |

## Uncertainty

- The depth of the bond in this calculation is 454.2 kJ/mol. The value of Pachucki is 458.1 (`data/P1/pachucki-2010`), so the basis misses about 1 percent of it.
- The basis is made of smooth functions, and a real cloud has a sharp point at each nucleus. So the small waves of the change within about 10 pm of a nucleus come from the method and not from nature.
- `fetch.py --check` adds up the cloud over all space. It finds 2.00 electrons, and the change adds up to zero within 0.01.
