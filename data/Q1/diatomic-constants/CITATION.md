# Citation

K. P. Huber and G. Herzberg, "Constants of Diatomic Molecules", in *NIST Chemistry WebBook*, NIST Standard Reference Database Number 69, <https://webbook.nist.gov/chemistry/>. The book reference is `huberherzberg2026`.

J. S. Coursey, D. J. Schwab, J. J. Tsai and R. A. Dragoset, *Atomic Weights and Isotopic Compositions with Relative Atomic Masses*, NIST. The book reference is `nistisotopes2015`.

## What the numbers are

The constants of the lowest state of nine molecules of two atoms in the gas. For each one the source fits the measured lines with two formulas. The vibration has the levels we (v + 1/2) - wexe (v + 1/2)^2 + weye (v + 1/2)^3. The turning has the constant be - alphae (v + 1/2).

## Files

| File | What it holds |
| --- | --- |
| `extract/constants.csv` | The formula, the name and the CAS number; the two atoms, by the names in `masses.csv`; the constants we, wexe, weye, be and alphae in wavenumbers (1/cm); and the length re at the lowest point of the energy curve in ångström, 1 Å = 100 pm |
| `extract/masses.csv` | The mass of each atom in units of u |

HCl and DCl are those with chlorine-35. An empty field means that the source gives no number. For O₂ the source has the constant of the turning only for the lowest vibration, in brackets, so the field `be` is empty.

## Uncertainty

- The pages give no uncertainty for the constants. For most of them the last printed digit is the guide.
- The formulas are fits. For H₂ two constants do not describe the upper half of the ladder.
- `fetch.py --check` computes be from the length and the masses. The two agree to 0.15 % or better. It also computes the force constants. Those of H₂ and D₂ and those of HCl and DCl agree to 0.3 %, as they must.
