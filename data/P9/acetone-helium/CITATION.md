# Citation

M. F. Link, J. F. Brewer, D. K. Farmer, A. R. Ravishankara, *Data for "Constraining the Acetone Photolysis Quantum Yield"*, Zenodo, 2025, doi:10.5281/zenodo.14610830. <https://zenodo.org/records/14610830>. Read on 2026-12-28.

The measurements are those of M. A. Blitz, D. E. Heard and M. J. Pilling, *The Journal of Physical Chemistry A* 110, 6742 (2006), doi:10.1021/jp056276g. The archive collects them in the workbook `Blitz_sensitivityStudies.xlsx`, sheet `RawData`.

## Files

| File | What it holds |
| --- | --- |
| `extract/points.csv` | all 189 rows for 295 K at eleven wavelengths: the helium atoms in a cubic centimetre, the value, its error, the row in the sheet and a remark |
| `extract/lines.csv` | our own fit of a straight line for each wavelength, and the yield compared with 248 nm |

A *value* is the signal at 248 nm divided by the signal at the other wavelength, both for the same number of absorbed photons. So the yield compared with 248 nm is one divided by the value.

## Uncertainty

- The errors in `points.csv` are those of the archive. The errors in `lines.csv` come from the weights of the fit. At several wavelengths the points scatter more than their errors allow (`chi2_per_freedom` far above 1), so the true doubt is larger.
- The row for 310.5 nm with 1.0 × 10¹⁷ helium atoms has the value 7571. This is an error of the file. It stands here as it was found and is not used in the fit.
- The series at 302 nm stands twice in the sheet, number for number. Each point is used once.
- The yield at 248 nm is not in these files. The laboratories do not agree on it: 0.37, 0.45 and 0.535 are named in the archive.
- The authors of the measurements report that the points bend for light above 300 nm, and all eleven wavelengths lie there. So the straight line gives too low a yield at no helium for most of them. A line through the points below 4 × 10¹⁷ atoms in a cubic centimetre alone changes the yield at 302 nm by 2 percent and raises those from 308 to 325 nm by 20 to 50 percent. At 308 nm the line lies far from the lowest point.
