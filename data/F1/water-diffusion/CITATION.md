# Citation

Olaf Dietrich, "Diffusion Coefficients of Water", 2018, <https://dtrx.de/od/diff/>, read on 2026-12-23. The book reference is `dietrich2018` in `refs/`. The page gives as sources of the two tables that we use:

- Table 2: A. J. Easteal, W. E. Price, L. A. Woolf, *Journal of the Chemical Society, Faraday Transactions 1* **85**, 1091 (1989), doi:10.1039/F19898501091.
- Table 6: K. T. Gillen and others, 1972, water that stays liquid below 0 °C.

The original papers were not read.

The viscosity is computed with equation 7 of IAPWS SR6-08(2011), "Revised Supplementary Release on Properties of Liquid Water at 0.1 MPa", <https://iapws.org/technical-guidance/release/LiquidWater>. The book reference is `iapws2011`.

## Files

| File | What it holds |
| --- | --- |
| `extract/water.csv` | `set`: the group. `T_K`: the temperature in kelvins. `D_um2_per_ms`: the diffusion coefficient in µm²/ms, which is the same as 10⁻⁹ m²/s. `viscosity_mPa_s`: the viscosity in mPa s, computed from the equation |

Table 6 of the page also has six values between 242.5 and 251.8 K. They are left out, because the equation for the viscosity holds only above 253.15 K.

## Uncertainty

- Easteal and others: 0.2 percent. The page says that the values are calculated from the results for water with heavy oxygen, times 1.0105.
- Gillen and others: 5 percent, at the 95 percent level.
- The viscosity: 1 percent, as the release says.
