# Citation

Jan von Zawidzki, "Über die Dampfdrucke binärer Flüssigkeitsgemische" (On the vapour pressures of liquid mixtures of two substances), *Zeitschrift für Physikalische Chemie* **35**, 129-203 (1900). doi:[10.1515/zpch-1900-3514](https://doi.org/10.1515/zpch-1900-3514). The scan is at the Internet Archive, item `sim_zeitschrift_physikalische_chemie_1900_35`; page 154 of the journal is image 163.

The book reference is `zawidzki1900` in `refs/zawidzki1900.yaml`. The paper is in German.

## What was measured

A liquid mixture stands in a warm bath of a fixed temperature. The author measures the pressure under which it boils there, and he lets a small part of its vapour turn into liquid in a second vessel. Then he finds the composition of both liquids from the way they bend light. So each row has the liquid, its vapour and the total pressure. The pressure of each substance is the total times its share in the vapour.

This is a data set to analyse. Do not repeat the experiment at home: these liquids belong in a laboratory.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/table-28.csv` | 154, 155 | Carbon disulfide (1) and acetone (2) at 35.17 °C, 37 rows |
| `extract/table-29.csv` | 155, 156 | Chloroform (1) and acetone (2) at 35.17 °C, 33 rows |
| `extract/table-30.csv` | 156 | Propylene bromide (1) and ethylene bromide (2) at 85.05 °C, 19 rows |
| `extract/table-39.csv` | 177 | Chloroform (1) and acetone (2): 16 means of rows of Table 29, and the values that the author computed |

The columns of Tables 28 to 30:

| Column | What it is |
| --- | --- |
| `x_percent` | Mole per cent of substance 1 in the liquid |
| `y_percent` | Mole per cent of substance 1 in the vapour, measured on the liquid that the vapour gave |
| `total_mmHg` | The total pressure, in mmHg |
| `p1_mmHg`, `p2_mmHg` | The parts of the two substances, in mmHg |

In Table 39 `x` is a mole fraction, and the three columns with `calc` hold the values of the author's equation, his "berechnet II". The paper also prints the refractive index of each liquid. It is not here.

## Two typings

Each table was typed two times from the page image, by one program that reads images. The second typing of Tables 28, 29 and 39 was made without a look at the first one. For Table 30 the program had seen a part of the first typing shortly before. The two typings are the same in each number. The computed columns of Table 39 were typed once; they follow from the equation of the paper. No person has compared the tables with the paper yet.

## Uncertainty

- **Pressure.** The author gives ±0.2 mmHg for a single value, and ±0.4 at most (pages 141 to 144).
- **Composition.** One minute of arc in the refraction is 0.12 to 0.22 mole per cent, and he can be wrong by more than one minute.
- **Errors in one direction.** The liquid changes a little while a part of it evaporates, and small drops can go over with the vapour. Both are worst near the pure liquids, where one share in the vapour is small.
- **The vapour is taken as ideal.** The parts of the pressure are the total times the share. This moves the values a little, and neither the paper nor the book corrects for it.
- **The liquids.** For acetone Regnault had 345.1 mmHg at 35 °C, near the 344.5 here at 35.17 °C. For chloroform he had 303.5 against 293.1, and he wrote himself that his chloroform was not pure enough.

## Misprints and misfits

- Table 39, row 4: the paper prints x = 0.2630. The row is the mean of rows 8 and 9 of Table 29, which have 26.57 and 27.04 per cent, so it must be 0.2680. The author computed his curve with 0.2630 too: his 48.5 mmHg follows from this number. The extract keeps the printed number, and the figures of the book use 0.2680.
- Table 28, rows 27 and 28 (72.20 and 71.97 per cent) are not in the order of the composition. The order is that of the paper.
