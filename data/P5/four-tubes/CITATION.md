# Citation

Computed for this book with `fetch.py`. Nothing in this folder is measured, and there is no source to fetch. The two widths that go in are from the paper of Swann and Gilbert, reprinted at https://doi.org/10.6028/NIST.SP.260-146, by way of the folder `data/P5/co-widths-2002`.

## What the numbers are

One line of a gas in four tubes. The amounts of the gas in the light are 1, 1, 2 and 20 units, and tubes B and C also hold another gas that makes the line wide. The amounts are invented. The width by motion, 0.0148 cm⁻¹, and the width by meetings at normal pressure, 0.13 cm⁻¹, are those of the line R(7) in the third step of carbon monoxide, computed from its mass and taken from `data/P5/co-widths-2002`. For the other gas we take the same width by meetings, which is an assumption.

Each line is seen by two machines whose windows are 0.01 and 0.25 cm⁻¹ wide at half height and have the shape of Gauss. A machine mixes the light and not the absorbance. The program mixes in this order too.

| File | What it holds |
| --- | --- |
| `extract/blunt.csv` | the absorbance that the machine with the window of 0.25 cm⁻¹ writes down, in thousandths, at 21 places around the middle of the line |
| `extract/heights-and-areas.csv` | for both machines the height, the area between 1 cm⁻¹ below and above the middle, and the full width at half height, from the fine grid of the program |

## Uncertainty

The steps of the computation are 0.001 cm⁻¹, and the line is followed to 3 cm⁻¹ on both sides. There is no noise in the numbers. A real machine has noise, and its window has another shape.
