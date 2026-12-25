# Citation

W. C. Swann and S. L. Gilbert, "Pressure-induced shift and broadening of 1560–1630-nm carbon monoxide wavelength-calibration lines", *Journal of the Optical Society of America B* 19 (2002), 2461 to 2467. It is printed again as Appendix C of S. L. Gilbert and W. C. Swann, *Carbon Monoxide Absorption References for 1560 nm to 1630 nm Wavelength Calibration*, NIST Special Publication 260-146 (2002), <https://doi.org/10.6028/NIST.SP.260-146>, and this print was read. The references of the book are `swann2002` for the paper and `gilbert2002` for the publication.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/widths.csv` | paper, Table 1, page 2465 | 14 lines of the third step of the shaking of carbon monoxide with carbon 12 and oxygen 16: the wavelength in a vacuum at no pressure, the shift for each unit of pressure, and the growth of the full width at half height for each unit of pressure, both in two units |

All numbers are measured, at 22 ± 2 °C and in the pure gas. The width is that of the part from meetings (the Lorentz part of the fitted line). The columns with `2sd` hold two standard deviations, as the paper prints them.

## Two typings

`extract/` was typed row by row, and `typed-again/` column by column from an enlarged picture of the page. The same reader, an AI agent, did both. Each width and each shift stands in the paper in two units, and `fetch.py --check` computes one from the other. All 28 pairs agree. No person has compared the table with the page yet.

## Uncertainty

Two standard deviations of a width are 2 to 5 percent. They stand in the table.

## The substance

Carbon monoxide is poisonous, and nobody can see or smell it. The numbers come from a national laboratory. The book uses them on paper only, and says nothing on how the gas was handled.
