# Citation

Marco Galli, Szilárd Sáringer, István Szilágyi and Gregor Trefalt, *Dataset from: A Simple Method to Determine Critical Coagulation Concentration from Electrophoretic Mobility*, Zenodo, published on 14 May 2020, <https://zenodo.org/records/3827096>, read on 2026-12-28. The book reference is `galli2020data`. The article to the data is open, <https://doi.org/10.3390/colloids4020020>, and its reference is `galli2020`.

The numbers of `extract/amidine.csv` come from six files of the record: `Fig1a_AmidineExp.txt`, `Fig1b_AmidineExp.txt`, `Fig2c_K3Exp.txt`, `Fig2c_K4Exp.txt`, `Fig2d_K3Exp.txt` and `Fig2d_K4Exp.txt`. Those of `extract/sulfate.csv` come from two more: `Fig1a_SulfateExp.txt` and `Fig1b_SulfateExp.txt`.

## What it holds

An experiment. Round grains of polystyrene with amidine groups on their surface carry a plus charge. They were put into salt water of pH 4.0, and the authors measured how fast they walk in an electric field and how fast they clump. All points are in `extract/amidine.csv`.

A second kind of grains has sulfate groups and carries a minus charge, so its mobility is negative. It was measured in NaCl only. Its points are in `extract/sulfate.csv`, with the same columns. The milestone of the volume (Chapter 12) uses both tables.

| Column | Meaning |
| --- | --- |
| `quantity` | `stability ratio`, the rate of the fastest clumping divided by the rate in this water, no unit; or `mobility`, the speed in an electric field, in $10^{-8}$ m²/(V s) |
| `salt` | `NaCl`, `K3Fe(CN)6` or `K4Fe(CN)6` |
| `concentration` | the salt in mol/L |
| `value` | the value of the quantity |

## Uncertainty

- The files give no uncertainty. The article says that a critical concentration from such points has an error of about 10 to 20 percent.
- At 0.18 and 0.20 mol/L of NaCl the ratio is 2.5 and 1.6. The article draws its calculated corner at 0.20 mol/L in the file of the figure, writes 225 mmol/L in the text, and has 0.23 mol/L in its table. The measured corner in the table is 0.20 mol/L.
- The article took a part of the points from older papers, which it names.
- The record holds other grains as well. We left them out.
