# Citation

D. Büchner and R. Pini, "Unary and Binary Dynamic Column Breakthrough Experiments with Carbon Dioxide and Nitrogen Imaged by X-ray Computed Tomography", *Langmuir* **42** (21), 14716-14732 (2026). doi:[10.1021/acs.langmuir.6c00250](https://doi.org/10.1021/acs.langmuir.6c00250).

The book reference is `buchner2026` in `refs/buchner2026.yaml`.

## What was measured

The authors let carbon dioxide or nitrogen into a bed of small rods, looked through the bed with X-rays, and found how much gas the solid holds. They did this at 294.15 K, at pressures from 0.1 to 9 bar, for two solids: a zeolite called 13X and an activated carbon. Then they put a curve through their points.

## Files

`extract/curves.csv` has the parameters of the four curves, from the table of the article. `fetch.py` reads them, so nobody typed them.

| Column | What it holds |
| --- | --- |
| `solid`, `gas` | Which solid, and which gas |
| `site` | 1 or 2. The curve is the sum of two parts |
| `q_mol_per_kg` | The most that this part can hold |
| `b0_m3_per_mol` | The strength of the hold, without the part that depends on the temperature |
| `dU_J_per_mol` | The energy of the hold |

With $c = p/(RT)$ and $b = b_0\,\mathrm{e}^{-\Delta U/(RT)}$ the amount on one kilogram is the sum of $q\,bc/(1 + bc)$ over the two parts.

## Uncertainty

- The authors give an uncertainty below 2 percent for carbon dioxide on the zeolite and below 4 percent on the carbon. For nitrogen it is much larger at low pressure, 52 to 92 percent for the lowest points.
- All points were measured at one temperature. The energies $\Delta U$ were *not* measured there. The authors took them from other papers. So a curve at another temperature is a model.
- The lowest pressure was 0.1 bar. A value at a lower pressure is read outside the measured range.
- Another batch of the same solid holds some percent more or less.
