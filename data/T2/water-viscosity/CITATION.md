# Citation

International Association for the Properties of Water and Steam, "Revised Supplementary Release on Properties of Liquid Water at 0.1 MPa", IAPWS SR6-08(2011), <https://iapws.org/technical-guidance/release/LiquidWater>. The book reference is `iapws2011` in `refs/`.

Equation 7 of the release gives the viscosity of liquid water at 0.1 MPa from 253.15 to 383.15 K. It is a formula that was fitted to many measurements. The measurements were not read.

## Files

| File | What it holds |
| --- | --- |
| `extract/water.csv` | `t_C`: the temperature in °C. `T_K`: the temperature in kelvins. `viscosity_mPa_s`: the viscosity in mPa s, computed from equation 7. `ln_viscosity`: the natural logarithm of this number |

The table is computed by `fetch.py`. At 298.15 K the program gives 890.00 µPa s, the check value in Table 8 of the release.

## Uncertainty

The release gives 1 percent for the viscosity. The last digits of the table are there to check the program, and they say nothing about water.
