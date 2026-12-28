# Citation

- **The curve:** P. J. Reimer, W. E. N. Austin, E. Bard and 39 others, "The IntCal20 Northern Hemisphere radiocarbon age calibration curve (0-55 cal kBP)", Radiocarbon 62 (2020) 725-757, <https://doi.org/10.1017/RDC.2020.41>. The file was loaded from <https://intcal.org/curves/intcal20.14c> on 28 December 2026.
- **The table of chances** was computed by `fetch.py`.

## What it holds

| File | What it holds |
| --- | --- |
| `raw/intcal20.14c` | 9,501 rows from 55,000 to 0 cal BP: the year, the radiocarbon age and its standard uncertainty, and the same as a difference from the standard |
| `extract/chances.csv` | The chance of each ten years between 440 and 181 BC for a count of 2,250 ± 25 BP |

## Uncertainty

- The curve has its own uncertainty in each year, in the third column. Around 300 BC it is about 14 years. `fetch.py` adds it to that of the count, square to square.
- The chances take all years as alike before the count. Between two rows of the file the curve is a straight line.
- Our program gives the dates of three published samples within five years. The papers used the program OxCal (bruins2025, rosemeadows2024).
- The counts in `fetch.py` for a sample, a standard and a background are ours. No laboratory measured them, and no find belongs to them.
