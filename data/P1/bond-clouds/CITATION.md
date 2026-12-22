# Citation

Calculated for Chemistry 3.0 with PySCF 2.15.1. The program is described in Qiming Sun and others, "PySCF: the Python-based simulations of chemistry framework", *WIREs Computational Molecular Science* **8**, e1340 (2018). doi:[10.1002/wcms.1340](https://doi.org/10.1002/wcms.1340). Address of the program: <https://pyscf.org>.

The distances of the nuclei are the measured bond lengths in the gas, 127.4552 pm for HCl and 236.0795 pm for NaCl, from the NIST Chemistry WebBook (`linstrom2026` in `refs/linstrom2026.yaml`). The measured dipole moments are from NSRDS-NBS 10 (`nelson1967`).

## What the numbers are

The clouds of all electrons of one HCl molecule and of one NaCl molecule, each on a cut through both nuclei. Method: density functional B3LYP. Basis: aug-cc-pVTZ for H and Cl, cc-pVTZ for Na.

## Files

The source is a calculation, so `SHA256SUMS` has the checksum of the program package that made it, as the Python Package Index gives it.

`extract/hcl-cloud.csv` and `extract/nacl-cloud.csv`:

| Column | What it holds |
| --- | --- |
| `z_pm` | The place along the line through the nuclei. H or Na is on the negative side, Cl on the positive side, and zero is in the middle |
| `x_pm` | The distance from this line |
| `cloud_e_per_nm3` | The cloud, in electrons for each cubic nanometre |

`extract/totals.csv` has for each molecule the number of electrons, the electrons that are farther than 40 pm from both nuclei, and the dipole moment in debye.

## Uncertainty

- The dipole moments that follow from the clouds are 1.107 D for HCl and 8.78 D for NaCl. Measured are 1.08 D and 9.00 D. So the calculation is 2 to 3 percent off in how far the charge has moved.
- `fetch.py --check` adds up the table outside two balls of 40 pm around the nuclei, and compares it with the finer grid of PySCF. The two agree within 0.3 electrons, or 3 percent. The cloud is steep at the edge of the balls, and this sets the limit.
- The basis is made of smooth functions, and a real cloud has a sharp point at each nucleus.
