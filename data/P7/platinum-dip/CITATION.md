# Citation

Kasinath Ojha, Katharina Doblhoff-Dier and Marc Koper, "Double-layer structure of the Pt(111)-aqueous electrolyte interface - capacitance data", Zenodo, version v1 (2022). doi:[10.5281/zenodo.5834860](https://doi.org/10.5281/zenodo.5834860).

The book reference is `ojha2022data` in `refs/ojha2022data.yaml`. The paper is `ojha2022`.

## What was measured

A single crystal of platinum with the face (111) hangs in water with 0.1 mmol/L of perchloric acid and a perchlorate salt. Its potential goes up from 0.10 V to 0.85 V and down again, 10 mV in each second, and the current is written down. The potential is measured against a hydrogen electrode in the same acid. The capacitance of the double layer is half of the difference of the two ways, divided by the speed and by the area. The paper gives the area, 0.08 cm².

## Files

`fetch.py` makes the four files from the archive, so nobody typed them.

| File | What it holds |
| --- | --- |
| `extract/sodium.csv` | sodium perchlorate, with 0, 0.1, 0.3, 0.5, 1 and 5 mmol/L (Fig. 2 of the paper) |
| `extract/lithium.csv` | lithium perchlorate, with 0, 0.1, 0.3, 0.6, 1 and 5 mmol/L (Fig. 2) |
| `extract/caesium.csv` | caesium perchlorate, the same six (Fig. 2) |
| `extract/four-salts.csv` | 0.3 mmol/L of the perchlorates of lithium, sodium, potassium and caesium (Fig. 5) |

`E_V` is the potential in volts, every 5 mV from 0.115 to 0.835 V. `up_0.1` is the current in nA on the way up with 0.1 mmol/L of the salt, and `down_0.1` is the current on the way down. In the last file the columns have the names of the four ions. Each value is the height of a straight line through the readings within 10 mV.

The curve of 0.3 mmol/L of lithium is the same in two of the files. The other three curves of the last file are other runs than those of the first and the third file. The sodium set has 0.5 where the two other sets have 0.6 mmol/L. The names of two files of lithium say "uL" and not "uM", and we read this as a slip of the pen.

## Uncertainty

- The files give no uncertainty, and each solution has one curve here. The paper says that the heights of the hills change from run to run.
- Two runs with 0.3 mmol/L of sodium perchlorate give 63 and 66 nA at 0.53 V. Two runs with caesium give 86 and 91 nA. So a height is good to some percent at best.
- The width of 10 mV smooths the curve. At the bottom of the first dip a width of 5 mV gives the same place.
- All capacitances go with one over the area. A wrong area changes each of them by the same factor.
