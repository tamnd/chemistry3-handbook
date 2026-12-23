# Citation

Calculated for Chemistry 3.0 with numpy 2.5.5, <https://numpy.org>. The values that the tables are compared with are from the page of the hydrogen ion in the NIST Chemistry WebBook (`linstrom2026` in `refs/linstrom2026.yaml`), <https://webbook.nist.gov/cgi/cbook.cgi?ID=C12184906&Mask=1000>. The constants are those of CODATA 2022 (`codata2022`).

## What the numbers are

One electron and two protons that stand still. This molecule has an exact answer. The tables have this answer, and beside it the answers of two simple functions, one at each proton. Energies are in hartree with the push of the two protons in them, and lengths in bohr. Two separate parts, H and a proton, have −0.5 hartree.

## Files

The source is a calculation, so `SHA256SUMS` has the checksum of the program package that made it, as the Python Package Index gives it.

| File | What it holds |
| --- | --- |
| `extract/curves.csv` | 16 distances. `E_g`, `Ek_g`, `Ep_g`: the lowest state, exact, with its kinetic and potential energy. `E_u`: the lowest state with a node in the middle, exact. `S`: overlap of the two unchanged functions. `E_sum` and `E_difference` with the parts of the sum: unchanged functions. `zeta`: the exponent with the lowest energy, and the energies that it gives |
| `extract/lowest.csv` | The lowest place of three curves, and one energy with p functions |
| `extract/charge.csv` | For five clouds at three distances: the share of the electron between the planes through the nuclei, the density at a nucleus and in the middle in electrons for each cubic bohr, and how much of the electron moved from two half atoms |
| `extract/shaking.csv` | The zero-point energy of three ions on the exact curve, the depth that it leaves, and the first step of the vibration |
| `extract/heh.csv` | One electron with a helium nucleus and a proton: the two lowest states, exact |

## Uncertainty

- The energies of the exact curve are converged to 1e-8 hartree for this equation. The equation leaves out relativity, the size of the proton and the motion of the nuclei.
- The depth less the zero-point energy is 2.6503 eV for H₂⁺, 2.6692 for HD⁺ and 2.6917 for D₂⁺. The WebBook has 2.6507, 2.6677 and 2.6919. So the motion of the nuclei with the electron is worth 0.2 to 1.5 thousandths of an electronvolt, and it is not in these tables.
- The numbers of `charge.csv` come from sums over a grid and are good to 1 in the last figure.
