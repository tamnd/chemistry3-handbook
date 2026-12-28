# Citation

Paul Iacomi and others, *pyGAPS: a framework for adsorption data analysis and processing*, example data of the repository, commit `34279c1`, <https://github.com/pauliacomi/pyGAPS/tree/34279c1bd373adfbde054ca75e33b695d1151a2b>, read on 2026-12-28. The book reference is `pygaps2026` in `refs/pygaps2026.yaml`.

The two files are `docs/examples/data/iast/MOF-5(Zn) CH4 298K.json` and `… C2H6 298K.json`.

## What it holds

`extract/gases.csv` has the amount of methane (up to 150 bar, 26 points) and of ethane (up to 50 bar, 19 points) that one gram of MOF-5 holds at 298 K. The pressures are absolute, in bar.

## Uncertainty

- The files give no uncertainty, and they do not say how the numbers were made.
- The pressures are round numbers from 0.0001 bar on, and the uptakes have twelve digits. No instrument gives such a table. We think that the points were computed with a program or taken from a fitted curve. The books say so where they use them.
- MOF-5 falls apart in moist air. The points belong to a dry solid.
