# Citation

The account of a leaf for Chapter 14 of Volume P9. Read on 2026-12-28.

| Name in `values.csv` | Source |
| --- | --- |
| `bjorkman1987` | O. Björkman and B. Demmig, *Planta* 170, 489 (1987), <https://doi.org/10.1007/bf00402983>. Only the abstract was read |
| `zhen2020` | S. Zhen and B. Bugbee, *Frontiers in Plant Science* 11, 581156 (2020), <https://doi.org/10.3389/fpls.2020.581156>, by way of `data/B2/photons-and-carbon` |
| `omlcchlorophylla2026` | Oregon Medical Laser Center, chlorophyll a, <https://omlc.org/spectra/PhotochemCAD/html/123.html>. The page names Weber, 1957, for the yield |
| `noble2017` | E. Noble and colleagues, *Plant Methods* 13, 48 (2017), <https://doi.org/10.1186/s13007-017-0201-7>, abstract and text |
| `zhu2008` | X.-G. Zhu, S. P. Long and D. R. Ort, *Current Opinion in Biotechnology* 19, 153 (2008), <https://doi.org/10.1016/j.copbio.2008.02.004>. Only the abstract was read |
| `nishiyama2021` | H. Nishiyama and colleagues, *Nature* 598, 304 (2021), <https://doi.org/10.1038/s41586-021-03907-3>. Only the abstract was read |

`house-plants.csv` is from Table 1 of R. Falcioni and colleagues, *Cells* 15, 514 (2026), <https://doi.org/10.3390/cells15060514>. `sunlight.csv` is computed from the standard spectrum ASTM G173-03 in the file `ASTMG173.csv` of pvlib-python, commit 2d0ed71e, <https://github.com/pvlib/pvlib-python/blob/2d0ed71e1308293b3081979404f8e90f2f2dde1e/pvlib/data/ASTMG173.csv>.

## Files

| File | What it holds |
| --- | --- |
| `extract/values.csv` | single numbers of the papers, with their error where the paper gives one |
| `extract/house-plants.csv` | three forms of the house plant *Epipremnum aureum*: mean and standard error of ten plants |
| `extract/sunlight.csv` | sunlight on the ground in bands of colour: watts and millimoles of photons on a square metre in a second |
| `extract/account.csv` | computed: the light for one mole of O₂ in kJ, and the share of it that is stored |

## Measured or computed

`values.csv` has a column for it. "Computed there" means that the authors computed it from a model. All of `account.csv` is ours. It takes 480 kJ as the energy that is stored with one mole of O₂. This is the Gibbs energy that Volume B2 uses, rounded.

## Uncertainty

- The errors in `values.csv` and `house-plants.csv` are those of the papers. For the plants with C₄ the abstract gives 0.0692 ± 0.004.
- The numbers of 1987 were measured with much CO₂. In the air of today a leaf with C₃ pays more photons.
- The house plants were measured in red and blue light, at 25 °C and with 400 parts of CO₂ in a million.
- The spectrum is a computed standard for a clear sky and a tilted surface. It is no measured day.
- An AI agent typed the numbers. No person has compared them with the papers yet.
