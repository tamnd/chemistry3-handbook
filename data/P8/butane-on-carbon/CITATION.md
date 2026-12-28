# Citation

Paul Iacomi and others, *pyGAPS: a framework for adsorption data analysis and processing*, example data of the repository, commit `34279c1`, <https://github.com/pauliacomi/pyGAPS/tree/34279c1bd373adfbde054ca75e33b695d1151a2b>, read on 2026-12-28. The book reference is `pygaps2026` in `refs/pygaps2026.yaml`.

The three files are `docs/examples/data/enth_isosteric/BAX 1500 C4H10 …K.json`.

## What it holds

`extract/butane.csv` has the amount of n-butane that one gram of a solid holds, at 298.15, 323.15 and 348.15 K and at pressures up to 2.2 bar: 56, 48 and 44 points. The pressures are absolute, in bar. The numbers are those of the files, without a change.

## Uncertainty

- The files give no uncertainty.
- The name of the files says BAX 1500, and the field for the solid says `TEST`. The files do not say who measured the points, when, or with which instrument. The notebook of the project that uses them says that there is "a bit of measurement error in the low pressure region".
- That the solid is an active carbon is what we read from the trade name. The files do not say it.
