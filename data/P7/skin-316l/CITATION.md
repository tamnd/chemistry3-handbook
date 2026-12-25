# Citation

T. Amand, M. Olivier and L. Bertolucci Coelho, *Potentiodynamic polarisation curves and pitting descriptors of 316L stainless steel in NaCl electrolyte*, version 2, Zenodo, 25 April 2025, <https://doi.org/10.5281/zenodo.15284154>. The book reference is `amand2025`.

## What it is

Pieces of the stainless steel 316L, about 1 cm² each, stood in water with sodium chloride for an hour. Then the potential rose by 0.5 mV in each second, and the current was written down. There are 28 pieces in each of three waters.

## Files

| File | What it holds |
| --- | --- |
| `extract/curve-c14.csv` | one curve in 0.005 mol/L, the piece c14: means of ten readings. `E_V_vs_AgAgCl` is against silver chloride in saturated KCl; `j_uA_cm2` takes the area as 1 cm² |
| `extract/breaks.csv` | for each piece the last potential with less than 10 µA/cm², which is where the skin broke for good, and the mean current density within 5 mV of +0.5 V against SHE. One piece never went over the limit, and its field is empty |

For the scale of SHE the book adds 0.197 V.

## Uncertainty

- The area is given only as "about 1 cm²", so a current density can be wrong by some percent.
- Our rule of 10 µA/cm² is a choice. The authors have their own rule, a learning machine. The middle values of both agree within 0.005 V: 0.939, 0.923 and 0.839 V against SHE by our rule, and 0.937, 0.918 and 0.837 V by theirs.
- The scatter between equal pieces is about 0.4 V, much more than any error of a reading.
