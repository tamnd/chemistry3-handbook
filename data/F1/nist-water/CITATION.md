# Citation

National Institute of Standards and Technology, *NIST Chemistry WebBook*, Standard Reference Database 69, "Thermophysical Properties of Fluid Systems", water, <https://webbook.nist.gov/chemistry/fluid/>, read on 2026-12-22. The book reference is `nistfluid2026` in `refs/`.

These are not readings. The page computes them from an equation for the properties of water that was fitted to the measurements of many laboratories.

## Files

| File | What it holds |
| --- | --- |
| `extract/density-1atm.csv` | `t_C`: the temperature in °C, from 1 to 10 in steps of 1. `density_kg_m3`: the density in kg/m³, with the four decimals of the page. The pressure is 1.01325 bar |
| `extract/density-1bar.csv` | `t_C`: from 20 to 65 °C in steps of 1. `density_kg_m3`: the density at 1 bar |
| `extract/density-25C.csv` | `p_bar`: the pressure from 1 to 101 bar in steps of 10. `density_kg_m3`: the density at 25 °C |
| `extract/pressure-closed.csv` | `t_C`: from 25 to 65 °C in steps of 5. `p_bar`: the pressure of water that is held at 997.048 kg/m³, so that its volume cannot change |

## Uncertainty

- The page gives no error for a single number.
- In `density-1atm.csv` the last decimal is rounded, so each number can be wrong by 0.00005 kg/m³ from the rounding. The place of the top, taken from the readings at 3, 4 and 5 °C, then has an error of about 0.001 °C.
- The parabola through the readings at 3, 4 and 5 °C has its top at 3.98 °C, and that through 2, 4 and 6 °C at 4.00 °C. This difference comes from the bend of the curve and not from the numbers.
- The numbers hold for pure water. A lake holds salts and air.
- The closed volume starts at 1.02 bar and not at 1 bar, because its density was given as 997.048 kg/m³ and the page has 997.0470 at 1 bar.
