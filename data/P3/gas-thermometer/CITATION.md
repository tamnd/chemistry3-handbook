# Citation

National Institute of Standards and Technology, *NIST Chemistry WebBook*, Standard Reference Database 69, "Thermophysical Properties of Fluid Systems", helium, nitrogen, carbon dioxide, toluene and water, <https://webbook.nist.gov/chemistry/fluid/>, read on 2026-12-22 and 2026-12-23. The book reference is `nistfluid2026` in `refs/`.

These are not readings. The pages compute them from equations that were fitted to the measurements of many laboratories. Each equation is built so that the gas becomes ideal when its density goes to zero. So the numbers show how a gas thermometer is used, and they do not prove that gases behave like this.

## Files

| File | What it holds |
| --- | --- |
| `extract/pressures.csv` | `gas` and `density_mol_L`: three gases, each at 0.01, 0.02, 0.03 and 0.04 mol/L. `p_273_bar`, `p_373_bar`, `p_505_bar`: the pressure in bar at 273.16 K, at 373.124 K and at 505.078 K, with the seven digits of the page |
| `extract/liquids.csv` | `liquid`: toluene or water. `t_C`: the temperature in °C, about every 10 °C from 0 to 100. `volume_cm3_g`: the volume of 1 g in cm³ at 1.01325 bar |
| `extract/nitrogen-cold.csv` | Nitrogen that is partly liquid. `T_K`: from 63.151 to 77.151 K in steps of 1. `p_bar`: the vapour pressure. `vapour_mol_L`: the density of the vapour above the liquid |
| `extract/gauge-simulated.csv` | **Simulated.** The pressures of nitrogen at 273.16 K and at 505.078 K as a gauge with four decimals could show them. `fetch.py` takes `pressures.csv`, adds a random error with a standard deviation of 0.0002 bar, and rounds. The seed is 1848. Nobody has read these numbers from an instrument |

## Uncertainty

- The pages give no error for a single number.
- The last digit is rounded. For a ratio of two pressures this gives an error of about 0.000001, or 0.0003 K.
- The four ratios of each gas lie on a straight line to better than 0.00001. The three lines start at 1.36595 for the bath of 373.124 K, and at 1.84900 to 1.84902 for that of 505.078 K. The difference of 0.00002 is 0.005 K, and it comes from the small bend of the line of carbon dioxide.
- At 0 °C the page of water begins at 0.01 °C, because its equation ends at the triple point.
