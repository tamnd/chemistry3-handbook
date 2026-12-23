# Citation

National Institute of Standards and Technology, *NIST Chemistry WebBook*, Standard Reference Database 69, "Thermophysical Properties of Fluid Systems", <https://webbook.nist.gov/chemistry/fluid/>, read on 2026-12-23: helium, hydrogen, nitrogen, oxygen, argon, methane, carbon dioxide, ammonia and water. The book reference is `nistgas2026` in `refs/`.

These are not readings. The page computes them for each gas from an equation of state that was fitted to the measurements of many laboratories.

## Files

| File | What it holds |
| --- | --- |
| `extract/isotherms.csv` | `gas`, `T_K`, `p_bar`, `V_L_mol` (the volume of one mole in L) and `state` (the word of the page). Carbon dioxide at the six temperatures of Andrews 1869 up to 115 bar, at 320 K, and at 0 °C and 1 atm; He, H2, N2, CH4 and CO2 at 298.15 K up to 1000 bar; H2, N2, CO2 and NH3 at 723.15 K up to 1000 bar; N2 and O2 at 284.01 K from 40 to 60 bar; N2 at 150, 175, 200, 225, 250, 275 and 310 K from 20 to 400 bar; N2, Ar, CH4, CO2, NH3 and H2O at 1.1, 1.2 and 1.5 times the critical temperature up to 6 times the critical pressure |
| `extract/one-bar.csv` | He, H2, N2, CO2 and NH3 at 1 bar: `gas`, `T_K`, `V_L_mol`, `throttle_K_bar` (the coefficient of Joule and Thomson in K/bar) and `state` |
| `extract/co2-boiling.csv` | the boiling line of carbon dioxide from 216.59 K to the critical point: `T_K`, `p_bar`, `V_liquid_L_mol`, `V_vapour_L_mol` |
| `extract/critical.csv` | the critical point of eight gases: `gas`, `T_K`, `p_bar`, `V_L_mol`, and `p_at_0.7_bar`, the boiling pressure at 0.7 of the critical temperature, between two rows of the page |

Where a line crosses the boiling line, the page gives the two volumes at the same pressure in two rows.

## Uncertainty

- The page gives no error for a single number. It has seven digits, and this is more than the equations are worth.
- Near the critical point the volume is least well known, because a small error of the pressure or of the temperature changes it much. The critical volume itself is good to two digits or so.
- The slope of $pV_\mathrm{m}/(RT)$ at 1 bar gives the second virial coefficient $B$. Seven digits of the volume leave an error of about 0.01 cm³/mol there. The error of the equation is larger, and the page does not give it.
- Carbon dioxide freezes at 0.71 of its critical temperature. The last column for this gas follows the boiling line a little below that point.
- At 723 K ammonia falls apart into nitrogen and hydrogen when a catalyst is there. The numbers are for ammonia that stays whole.
