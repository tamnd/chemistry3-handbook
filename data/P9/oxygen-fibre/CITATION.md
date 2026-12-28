# Citation

L. Witthauer, *Data for the publication: "Development and In-Vivo Validation of a Portable Phosphorescence Lifetime-Based Fiber-Optic Oxygen Sensor"*, Zenodo, 2023, doi:10.5281/zenodo.7568650. <https://zenodo.org/records/7568650>. Read on 2026-12-28.

We read the calibration files of the archive and one record of the pressure, by asking for these parts of the zip file only. The archive also holds measurements in animals. We did not open them, and nothing here comes from them.

## Files

| File | What it holds |
| --- | --- |
| `extract/fits.csv` | the seven calibrations of three fibres, each with the three constants of its authors' fit and their errors |
| `extract/steps.csv` | for fibre 1 at three temperatures: 14 steps of the pressure of oxygen, the mean of ten lifetimes for each, the scatter of the ten, and the pressure that the fit gives back |

The authors fit a lifetime with $\tau = I_0/(1 + k_0p) + f$, with $p$ in millimetres of mercury. The lifetime without oxygen is then $I_0 + f$.

## Uncertainty

- The errors in `fits.csv` are those of the archive.
- The files give 140 lifetimes for each run in rising order, without their pressures. The pressure stands in the record of a second instrument in the same gas. It rose in 14 steps of five minutes. We cut the 140 lifetimes into 14 groups of ten and put the two lists side by side. **This pairing is ours.** Neighbouring steps at high pressure lie close together, so a few lifetimes can stand in the wrong group there.
- A single lifetime has an error of about 2.4 µs in the files. The ten of one group scatter by less than 1 µs, also because they were sorted.
- Up to 80 mmHg the fit gives the pressure back within 5 mmHg, and at about 100 mmHg within 2. At the last step it is wrong by 22 to 37 mmHg: 173.6 for 151.5 at 24.94 °C.
- The temperature is the one in the calibration files. The second instrument shows 0.6 °C less in the first run and up to 1.8 °C more in the third one.
