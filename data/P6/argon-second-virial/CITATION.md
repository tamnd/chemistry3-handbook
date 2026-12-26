# Citation

National Institute of Standards and Technology, *NIST Chemistry WebBook*, Standard Reference Database 69, "Thermophysical Properties of Fluid Systems", <https://webbook.nist.gov/chemistry/fluid/>, read on 2026-12-24: argon, helium, neon, krypton, xenon, nitrogen, oxygen, carbon monoxide, methane and ethene. The book reference is `nistgas2026` in `refs/`.

These are not readings. The page computes the volumes from an equation of state for each gas that was fitted to the measurements of many laboratories. The second virial coefficients are made by our own program from these volumes.

## Files

| File | What it holds |
| --- | --- |
| `extract/argon.csv` | `T_K`, `B_cm3_mol` and `in_the_table_of_nine` (yes for the nine values that the text prints): the second virial coefficient of argon at 18 temperatures, from the volumes at 0.1, 0.2, 0.3, 0.4 and 0.5 bar with a straight line to zero pressure |
| `extract/gases.csv` | `gas`, `T_K`, `B_cm3_mol`, `critical_T_K`, `critical_p_bar`: the same for nine gases, from the volumes at 0.2 and 0.4 bar, with the critical point that the page gives |
| `extract/argon-300K.csv` | `p_bar`, `V_cm3_mol`: argon at 300 K from 20 to 1000 bar |
| `extract/single.csv` | `gas`, `T_K`, `p_bar`, `V_cm3_mol`: argon and neon at 150 K and 1 bar, argon at 200 K and 10 bar |

## How B was made

`B` is the limit of `V - RT/p` at zero pressure. This is a small difference of two large numbers. Each equation of the page was fitted with the gas constant of its time, 8.31451, 8.3144598 or 8.3143(4) J/(mol K). With another constant `B` of argon at 700 K would be wrong by 3 cm³/mol. The program takes the hottest volumes and finds from them which constant the page has used.

## Uncertainty

- The page gives no error for a single number, and none for `B`.
- The way to zero pressure leaves an error of a few hundredths of 1 cm³/mol, and more for the coldest points of `gases.csv`, which lie near the boiling line. For argon at 90 K a line and a parabola through the five points differ by 0.1.
- For the heaviest gases at low temperature the vapour at 0.4 bar may be a liquid. Those rows are left out.
