# Citation

Paul Iacomi and others, *pyGAPS: a framework for adsorption data analysis and processing*, example data of the repository, commit `34279c1`, <https://github.com/pauliacomi/pyGAPS/tree/34279c1bd373adfbde054ca75e33b695d1151a2b>, read on 2026-12-28. The book reference is `pygaps2026` in `refs/pygaps2026.yaml`.

The file is `docs/examples/data/characterisation/NaY N2 77K.json`.

## What it holds

`extract/nitrogen.csv` has the amount of nitrogen that one gram of the zeolite NaY holds at 77.355 K: 67 points on the way up (`ads`) and 35 on the way down (`des`). The column `pressure_bar` is that of the file.

## Uncertainty

- The file gives no uncertainty. It names an instrument (Triflex) and a laboratory (MADIREL), and it calls the batch `Test`: the points are there to try a program.
- The file has the pressure in bar. The column `relative_pressure` is that number divided by 1.01325 bar, the vapour pressure of liquid nitrogen at 77.355 K, its boiling point at 1 atm. An instrument measures this pressure beside the sample; the file does not say which value it found.
- The holes of NaY are so narrow that no layers lie on layers. A "BET area" of it is a number to compare, and no area.
