# Citation

- **All numbers** are from the Computational Chemistry Comparison and Benchmark Database (CCCBDB), NIST Standard Reference Database 101, Release 22, May 2022, editor Russell D. Johnson III, <https://cccbdb.nist.gov/>. We asked five pages on 28 December 2026: Mulliken charges, charges from the electrostatic potential, dipole moments, gaps, and the page that lays the highest occupied orbital beside the ionization energy.

Others computed the charges, dipole moments, levels and gaps. Only the column `measured_price_eV` is measured.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/water.csv` | water by HF and B3LYP in nine sets: the charge of oxygen by Mulliken's rule in e, the dipole moment in D, the energy of the highest filled level and the gap in eV |
| `extract/field.csv` | water by B3LYP in four sets: the charge of oxygen by Mulliken's rule and from the electrostatic potential |
| `extract/levels.csv` | ten molecules by HF and B3LYP with aug-cc-pVTZ: the highest filled level, the measured ionization energy in eV, and its kind |
| `extract/gaps.csv` | water, ethene and formaldehyde by five methods with aug-cc-pVTZ: the gap in eV |

The source prints the levels with the sign turned. We print the levels themselves. Its names PBEPBE and PBE1PBE are PBE and PBE0 here.

## Uncertainty

- Each number belongs to the structure that its own method and set found. So two rows differ in the shape of the molecule too.
- The kind "vertical" is the ionization energy with the nuclei held still. For hydrogen the source has only the adiabatic one, 15.426 eV, and it says so.
- The source gives no uncertainty for the measured vertical energies.
- The set "Sadlej_pVTZ" has the name that the source uses. We did not open the paper of this set.
- `fetch.py --check` compares the charge of oxygen with our own runs in `data/Q2/charges-3`. It is 0.059 e less negative in STO-3G, where the two shapes differ, and 0.020 e less negative in 6-31G*. We do not know the reason of the second difference.
