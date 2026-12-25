# Citation

Computed for this book with `fetch.py`. No machine wrote these signals, and there is no source to fetch.

## What the numbers are

The raw signal of a machine with one moving mirror, once with hydrogen chloride in the light and once with an empty tube. Measured are only the places of the lines, from Table 9 of `plyler1960` (https://doi.org/10.6028/NBS.MONO.16). The strengths of the lines are calculated for 298 K, each line is 0.15 cm⁻¹ wide, and the highest one has the absorbance 1. The light is that of a glowing rod of 1300 K behind a plate and a detector whose limits we drew by hand. The lines beyond the measured ones are placed with constants that were fitted to them.

One reading is taken for each wave of a red line with 15,798 waves in a centimetre of vacuum. The difference of the two ways goes from 0 to 4.15 cm.

| File | What it holds |
| --- | --- |
| `extract/raw.csv` | the number of the reading, the signal with the gas and the signal of the empty tube, in millionths of the spike of the empty tube, 65,536 rows |
| `extract/spectra.csv` | the absorbance in thousandths at 22 places around 2925 cm⁻¹, from the first 8192, 16,384, 32,768 and 65,536 readings, with a soft end |
| `extract/quiet.csv` | the absorbance in hundred-thousandths at 20 places without a line, from half of the readings, for one scan and for the mean of sixteen |

## Uncertainty

The noise is made by a program with fixed random numbers. One scan has a spread of 20 millionths of the spike for each reading, and `raw.csv` is the mean of sixteen scans, with a spread of 5 millionths. A real signal has more faults: a plate that delays each colour differently, a beam that is not quite parallel, a mirror that trembles, and the air of the room.
