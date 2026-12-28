# Citation

Meng Wang, W. J. Huang, F. G. Kondev, G. Audi and S. Naimi, "The AME 2020 atomic mass evaluation (II). Tables, graphs and references", *Chinese Physics C* 45 (3), 030003 (2021), <https://doi.org/10.1088/1674-1137/abddaf>. The first part, with the method, is by W. J. Huang and the same authors, 030002, <https://doi.org/10.1088/1674-1137/abddb0>. The file `mass_1.mas20` is from the Atomic Mass Data Center at the International Atomic Energy Agency, <https://www-nds.iaea.org/amdc/>, read on 2026-12-28. In the references of the book it is `wang2021b`.

## Files

| File | What it holds |
| --- | --- |
| `extract/masses.csv` | 3558 rows: protons, neutrons, symbol, mass excess of the atom and its uncertainty in keV, binding energy for each particle in keV, and "yes" where the value was estimated |

The mass of the atom in u is the mass number plus the mass excess divided by 931,494.10242 keV. The binding energy counts from hydrogen-1 atoms and neutrons.

## Uncertainty

- The column `unc_keV` has the uncertainty of the mass excess. For the stable nuclides it is mostly below 3 keV, and for helium-4 far below 0.001 keV.
- Rows with "yes" are not measured. The evaluators estimated them from their neighbours. The text of Chapter 2 uses none of them. The curve of the whole valley on the map does.
