# Citation

Paul Iacomi and others, *pyGAPS: a framework for adsorption data analysis and processing*, example data of the repository, commit `34279c1`, <https://github.com/pauliacomi/pyGAPS/tree/34279c1bd373adfbde054ca75e33b695d1151a2b>, read on 2026-12-28. The book reference is `pygaps2026` in `refs/pygaps2026.yaml`.

The file is `docs/examples/data/characterisation/SiO2 N2 77K.json`.

## What it holds

`extract/nitrogen.csv` has the amount of nitrogen that one gram of a silica holds at 77.355 K: 27 points on the way up (`ads`) and 15 on the way down (`des`). The column `pressure_bar` is that of the file.

`extract/lichrospher.csv` has 102 points of nitrogen on LiChrospher Si-1000, a silica with wide holes that serves as a reference. It is the file `src/pygaps/data/stdiso/LiChrospher Si-1000 silica.csv`. The head of the file names the paper <https://doi.org/10.1021/la990136e>, a layer of 0.2677 mmol/g and a BET area of 26.116 m²/g.

## Uncertainty

- The file gives no uncertainty. It names an instrument (Triflex) and a laboratory (MADIREL), and it calls the batch `Test`: the points are there to try a program.
- The file has the pressure in bar. The column `relative_pressure` is that number divided by 1.01325 bar, the vapour pressure of liquid nitrogen at 77.355 K, its boiling point at 1 atm. An instrument measures this pressure beside the sample; the file does not say which value it found.
- The file does not say which silica it is.
- We did not open the paper that the file of LiChrospher names. That the points come from it is what the file says.
